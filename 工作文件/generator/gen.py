"""Generate the public site. Run with --check for a read-only comparison."""

import argparse
import os
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from build import build_site
from layout import ROOT


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report stale outputs without writing")
    args = parser.parse_args()
    output = Path(os.environ.get("SITE_ROOT") or ROOT).resolve()
    files = build_site()
    changed = []
    for path, data in files.items():
        target = output / path
        if not target.resolve().is_relative_to(output):
            raise ValueError(f"Output path leaves SITE_ROOT: {path}")
        if not target.is_file() or target.read_text("utf-8") != data:
            changed.append(path)
    if args.check and changed:
        print("Out of date:", *changed, sep="\n  ", file=sys.stderr)
        return 1
    for path in changed:
        target = output / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(files[path], encoding="utf-8", newline="\n")
    print(f"{len(files)} outputs checked, {len(changed)} updated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
