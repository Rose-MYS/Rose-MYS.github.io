"""Assemble a clean, explicitly scoped Pages directory, also useful for local previews."""
import argparse
from pathlib import Path
from shutil import copyfile

from layout import ROOT

# Only ship reviewed assets. The generator, notes, personal references and .git stay local.
STATIC = (
    "assets/favicon.svg", "assets/rose-card.png",
    *(f"assets/piano/{note}.mp3" for note in ("C5", "Ds5", "Fs5", "A5", "C6", "Ds6")),
    "projects/shapesound/play/index.html",
    "projects/auto-transcription/score-preview.svg",
    "projects/auto-transcription/img/chopin-before.jpg", "projects/auto-transcription/img/chopin-after.jpg",
    "projects/auto-transcription/img/grieg-before.jpg", "projects/auto-transcription/img/grieg-after.jpg",
    "projects/bspline/img/diff-vs-paper.png", "projects/mobiustring/img/gallery-512.jpg",
    "projects/sandpile/img/deficit-vs-paper.png", "projects/stable-fluids/img/four-steps.png",
    "projects/usage-dashboard/img/by-model.jpg", "projects/usage-dashboard/img/dashboard.jpg",
    "writing/research-notes-01/notes.css", "writing/research-notes-01/research-notes-01.pdf",
)


def stage(target):
    from build import build_site
    from writing import load_articles
    articles = load_articles()
    files = build_site(articles=articles)
    assets = {path: ROOT / path for path in STATIC}
    assets.update({a["cover"]: ROOT / a["cover"] for a in articles if "cover" in a})
    if target.exists() and any(target.iterdir()):
        raise ValueError("Choose an empty destination")
    for src in assets.values():
        if not src.is_file() or not src.resolve().is_relative_to(ROOT) or src.is_symlink():
            raise ValueError(f"Invalid asset: {src}")
    for path, data in files.items():
        dst = target / path
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(data, encoding="utf-8", newline="\n")
    for path, src in assets.items():
        dst = target / path
        dst.parent.mkdir(parents=True, exist_ok=True)
        copyfile(src, dst)
    print(f"Staged {len(files)} outputs and {len(assets)} assets.")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    stage(parser.parse_args().target.resolve())
