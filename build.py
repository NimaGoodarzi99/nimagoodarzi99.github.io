#!/usr/bin/env python3
"""Build every page of the site from content/site.json.

    python3 build.py            write the pages into this folder
    python3 build.py some/dir   write them somewhere else (for a dry run)

Content lives in content/site.json. Each layout in layouts/ turns that same
content into its own pages, so a wording change is made once.
Needs only Python 3; no packages to install.
"""
import json
import pathlib
import sys

sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from layouts import main as main_layout    # noqa: E402
from layouts import split as split_layout  # noqa: E402

# The alternative split-screen layout is switched off. To build it again (it is written to split/),
# add split_layout back to this list.
LAYOUTS = [main_layout]


def build(out_dir):
    data = json.loads((ROOT / "content" / "site.json").read_text(encoding="utf-8"))
    for layout in LAYOUTS:
        for rel_path, page in layout.render(data).items():
            target = out_dir / rel_path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(page, encoding="utf-8")
            print("wrote", target.relative_to(out_dir))


if __name__ == "__main__":
    build(pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT)
