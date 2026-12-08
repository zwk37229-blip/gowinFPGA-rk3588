"""Restore verified third-party build inputs from the original delivery tree."""
from pathlib import Path
import argparse
import hashlib
import shutil
from tempfile import NamedTemporaryFile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("original", type=Path)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
hashes = {line[66:]: line[:64] for line in (root / "metadata/upstream-sha256.txt").read_text(encoding="utf-8-sig").splitlines() if line}
names = (root / "metadata/build-inputs.txt").read_text(encoding="utf8").splitlines()
for name in names:
    for file in [args.original / name, root / name]:
        if file == root / name and not file.exists():
            continue
        if hashlib.sha256(file.read_bytes()).hexdigest() != hashes[name]:
            raise SystemExit(f"Original bytes required: {file}")
for name in names:
    target = root / name
    if target.exists():
        continue
    target.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=target.parent, delete=False) as temp:
        staged = Path(temp.name)
    try:
        shutil.copyfile(args.original / name, staged)
        if hashlib.sha256(staged.read_bytes()).hexdigest() != hashes[name]:
            raise SystemExit(f"Copy mismatch: {name}")
        staged.replace(target)
    finally:
        staged.unlink(missing_ok=True)
print(f"Verified {len(names)} build inputs")
