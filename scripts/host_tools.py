#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Stage or check the pinned M811 host subset offline. OpenAI Codex."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[1]
EXPECTED = "4f35a5462ca62d1df86a4bbf212b4847b7fa747e9e4afa910f56be8d12348962"


def require(ok, reason):
    if not ok:
        raise SystemExit(reason)


def inventory():
    meta = json.loads((ROOT / "host-tools.json").read_text(encoding="utf-8"))
    names = meta["files"]
    require(len(names) == 179 and sorted(set(names)) == names, "Invalid subset")
    for name in names:
        path = Path(name)
        require(not path.is_absolute() and ".." not in path.parts and ".git" not in path.parts
                and path.as_posix() == name and "\n" not in name, "Invalid name")
    require(meta["sha256"] == EXPECTED and meta["destination"] == "prebuilts/tools",
            "Incorrect host metadata")
    return meta


def verify(dest, meta):
    require(dest.is_dir() and dest.resolve() == dest, "Missing or linked host tool directory")
    files = []
    for path in dest.rglob("*"):
        require(not path.is_symlink() and (path.is_dir() or path.is_file()), "Unexpected entry")
        if path.is_file():
            files.append(path.relative_to(dest).as_posix())
    require(sorted(files) == meta["files"], "Missing or extra host tools")
    hashes = hashlib.sha256()
    for name in meta["files"]:
        digest = hashlib.sha256((dest / name).read_bytes()).hexdigest()
        hashes.update(f"{digest}  {name}\n".encode("utf-8"))
    require(hashes.hexdigest() == EXPECTED, "Content mismatch")


def stage(source, dest, meta):
    require(source.is_dir() and source.resolve() == source, "Need a separate local checkout")
    require(dest.parent.resolve() == dest.parent and dest.parent.is_dir()
            and not dest.exists() and not dest.is_symlink(), "Destination must be new")
    require(source not in dest.parents and ROOT not in dest.parents, "Keep checkouts separate")
    for ref, field in (("HEAD", "revision"), ("HEAD^{tree}", "tree")):
        value = subprocess.check_output(["git", "--no-optional-locks", "-C", source,
                                         "rev-parse", ref], text=True,
                                        env=dict(os.environ, GIT_ALLOW_PROTOCOL=""))
        require(value.strip() == meta[field], "Wrong source revision")
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        new = Path(temp) / "tools"
        for name in meta["files"]:
            src, dst = source / name, new / name
            require(src.resolve() == src and src.is_file(), "Missing or linked source")
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
        verify(new, meta)
        require(not dest.exists() and not dest.is_symlink(), "Destination appeared")
        new.rename(dest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("platform", type=Path)
    parser.add_argument("--source", type=Path, help="Separate checkout to copy from")
    args = parser.parse_args()
    root = args.platform.absolute()
    require(root.resolve() == root and (root / "build/core/version_defaults.mk").is_file(),
            "Use a real platform checkout")
    meta = inventory()
    dest = root / meta["destination"]
    if args.source is not None:
        stage(args.source.absolute(), dest, meta)
    verify(dest, meta)
    print("Verified 179 host files", EXPECTED)


if __name__ == "__main__":
    main()
