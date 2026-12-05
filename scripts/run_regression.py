"""Run each upstream test in its own working directory; compare sample bytes."""
import subprocess
import sys
import tempfile
from pathlib import Path
import shutil

exe, source, name = sys.argv[1:]
source = Path(source)
with tempfile.TemporaryDirectory(prefix=name + "-") as tmp:
    work = Path(tmp)
    for path in source.glob("*.dat"):
        shutil.copyfile(path, work / path.name)
    result = subprocess.run([str(Path(exe).resolve())], cwd=work, check=True,
                            stdout=subprocess.PIPE)
    sys.stdout.buffer.write(result.stdout)
    if name == "test_sample":
        if result.stdout != (source / "sample.correct").read_bytes():
            raise SystemExit("sample.correct mismatch")
        if (work / "test.gb").read_bytes() != (source / "test.correct").read_bytes():
            raise SystemExit("test.correct mismatch")
