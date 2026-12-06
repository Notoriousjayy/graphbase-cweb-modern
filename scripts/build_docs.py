"""Strict isolated CWEB/plain-TeX document builder, shared by local and CI."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
WARNING = re.compile(r"(?im)^(?:.*\bwarning\b[: ]|(?:Over|Under)full \\[hv]box|! |.*(?:undefined references|Rerun to get|Pardon me|Did you see the warning message))")
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def validate_pdf(path):
    if not path.is_file() or path.stat().st_size < 20:
        raise ValueError(f"missing/empty PDF: {path.name}")
    data = path.read_bytes()
    if not data.startswith(b"%PDF-") or b"%%EOF" not in data[-2048:]:
        raise ValueError(f"invalid PDF envelope: {path.name}")

def safe_relative(value):
    p = Path(value)
    if p.is_absolute() or ".." in p.parts:
        raise ValueError(f"unsafe inventory path: {value}")
    return p

def reject_diagnostics(text, log_name):
    diagnostics = [line.strip() for line in text.splitlines() if WARNING.search(line)]
    if diagnostics:
        raise RuntimeError(f"unexpected diagnostic; {log_name}: " + " | ".join(diagnostics))

def run(command, cwd, env, log, *, check_warnings=True):
    result = subprocess.run(command, cwd=cwd, env=env, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, errors="replace")
    log.write_text(result.stdout, encoding="utf-8")
    if result.returncode:
        raise RuntimeError(f"{command[0]} exited {result.returncode}; {log.name}")
    if check_warnings:
        reject_diagnostics(result.stdout, log.name)

def build(root, inventory, output, cweave, pdftex):
    output = output.resolve()
    # Never remove or overwrite a pre-existing result tree, including tracked PDFs.
    if output.exists():
        raise ValueError(f"output already exists; use a fresh directory: {output}")
    entries = inventory["documents"]
    ids, paths = set(), set()
    for entry in entries:
        dest = safe_relative(entry["output"])
        src = safe_relative(entry["source"])
        if "change" in entry:
            change = safe_relative(entry["change"])
            if not (root / change).is_file() or change.suffix != ".ch" or src.suffix != ".w":
                raise ValueError(f"invalid documentation change file: {change}")
        if dest.suffix != ".pdf" or entry["id"] in ids or dest in paths:
            raise ValueError(f"duplicate or invalid inventory entry: {entry}")
        if not (root / src).is_file():
            raise ValueError(f"missing source: {src}")
        ids.add(entry["id"])
        paths.add(dest)
    if not entries:
        raise ValueError("empty inventory")
    output.mkdir(parents=True)
    logs = output / "logs"
    logs.mkdir()
    env = dict(os.environ, TZ="UTC", LC_ALL="C.UTF-8")
    epoch = subprocess.run(["git", "-C", str(root), "log", "-1", "--format=%ct"],
                           capture_output=True, text=True)
    if epoch.returncode == 0 and epoch.stdout.strip().isdigit():
        env.setdefault("SOURCE_DATE_EPOCH", epoch.stdout.strip())
    env["TEXINPUTS"] = str(root / "cweb") + os.pathsep
    records = []
    for index, entry in enumerate(entries):
        source = root / entry["source"]
        dest = output / "pdfs" / entry["output"]
        record = dict(entry, source_sha256=digest(source), status="failed")
        try:
            with tempfile.TemporaryDirectory(prefix="weave-") as tmp:
                work = Path(tmp)
                # Stage canonical inputs only, never pre-existing woven outputs.
                for item in source.parent.iterdir():
                    if item.is_file() and item.suffix in (".w", ".ch", ".h", ".texmap", ".plaintex"):
                        shutil.copyfile(item, work / item.name)
                shutil.copyfile(source, work / source.name)
                if source.suffix == ".w":
                    cmd = [cweave, source.name]
                    change = source.with_suffix(".ch")
                    if "change" in entry:
                        if change.exists():
                            raise ValueError("ambiguous change files: explicit and adjacent")
                        selected = root / entry["change"]
                        shutil.copyfile(selected, work / "documentation-overlay.ch")
                        cmd.append("documentation-overlay.ch")
                        record["change_sha256"] = digest(selected)
                    elif change.exists():
                        cmd.append(change.name)
                    run(cmd, work, env, logs / f"{index:03d}-weave.log")
                    tex = source.with_suffix(".tex").name
                else:
                    tex = source.name
                if not (work / tex).is_file():
                    raise ValueError("missing woven source")
                cmd = [pdftex, "-interaction=nonstopmode", "-halt-on-error",
                       "-file-line-error", "-no-shell-escape", tex]
                run(cmd, work, env, logs / f"{index:03d}-tex-pass1.log", check_warnings=False)
                run(cmd, work, env, logs / f"{index:03d}-tex-pass2.log")
                texlog = work / (source.stem + ".log")
                if texlog.exists():
                    shutil.copyfile(texlog, logs / f"{index:03d}-tex-engine.log")
                    reject_diagnostics(texlog.read_text(errors="replace"), texlog.name)
                pdf = work / (source.stem + ".pdf")
                validate_pdf(pdf)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(pdf, dest)
                record.update(status="passed", output_sha256=digest(dest), unexpected_warnings=0)
        except (OSError, RuntimeError, ValueError) as error:
            record["error"] = str(error)
            print(f"FAIL {entry['id']}: {error}", flush=True)
        else:
            print(f"PASS {entry['id']}", flush=True)
        records.append(record)
    report = {"documents": records, "expected": len(entries),
              "passed": sum(r["status"] == "passed" for r in records)}
    (output / "manifest.json").write_text(json.dumps(report, indent=2) + "\n")
    return report["passed"] == len(entries)

def resolve_executable(name):
    found = shutil.which(name)
    return str(Path(found).resolve()) if found else None

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--cweave", required=True)
    parser.add_argument("--pdftex", default="pdftex")
    args = parser.parse_args()
    cweave = resolve_executable(args.cweave)
    pdftex = resolve_executable(args.pdftex)
    if not cweave or not pdftex:
        raise SystemExit("Required vendored CWEAVE and pdftex executables unavailable")
    inventory = json.loads((ROOT / "docs/document-inventory.json").read_text())
    return 0 if build(ROOT, inventory, args.output, cweave, pdftex) else 1

if __name__ == "__main__":
    raise SystemExit(main())
