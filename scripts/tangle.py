"""Run a vendored CTANGLE executable in isolated staging and copy declared outputs."""
import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("--tool", required=True, type=Path)
p.add_argument("--source", required=True, type=Path)
p.add_argument("--output", required=True, type=Path)
p.add_argument("--change", type=Path)
p.add_argument("--expect", nargs="+", required=True)
a = p.parse_args()
with tempfile.TemporaryDirectory(prefix="tangle-") as tmp:
    stage = Path(tmp)
    for src in a.source.parent.iterdir():
        if src.is_file() and src.suffix in (".w", ".h", ".ch"):
            shutil.copyfile(src, stage / src.name)
    command = [str(a.tool.resolve()), a.source.name]
    if a.change:
        shutil.copyfile(a.change, stage / "selected.ch")
        command.append("selected.ch")
    subprocess.run(command, cwd=stage, check=True)
    a.output.mkdir(parents=True, exist_ok=True)
    for name in a.expect:
        src = stage / name
        if not src.is_file() or not src.stat().st_size:
            raise SystemExit(f"Missing generated file: {name}")
        shutil.copyfile(src, a.output / name)
