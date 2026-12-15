# SPDX-License-Identifier: Apache-2.0
"""Create a reproducible Echo source ZIP from a reviewed checkout."""
import hashlib
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent
NAME = "echo-0.2.0-source"
FILES = ("LICENSE", "NOTICE", "echo.py", "requirements.txt")


def build(root=ROOT):
    root = Path(root).resolve(strict=True)
    data = {}
    for name in FILES:
        path = root / name
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Expected regular file: {name}")
        data[NAME + "/" + name] = path.read_bytes()
    compile(data[NAME + "/echo.py"], "echo.py", "exec")
    folder = root / "dist"
    if folder.is_symlink():
        raise ValueError("Refusing linked output directory")
    folder.mkdir(exist_ok=True)
    target = folder / (NAME + ".zip")
    with zipfile.ZipFile(target, "x") as archive:
        for name, content in data.items():
            entry = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, content)
    with zipfile.ZipFile(target) as check:
        if check.namelist() != list(data) or any(check.read(k) != v for k, v in data.items()):
            raise ValueError("Archive verification failed")
    return target


if __name__ == "__main__":
    output = build()
    print(hashlib.sha256(output.read_bytes()).hexdigest(), output.name)
