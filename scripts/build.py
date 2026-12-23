#!/usr/bin/env python3
"""Build the dashboard from the project folders.

  python scripts/build.py            build into _site/
  python scripts/build.py --check    only check the project folders

Every folder in projects/ becomes a card. Nothing in a folder is compulsory:
if the README is missing or unfinished, the card says so.
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
PROJECTS = ROOT / "projects"
OUT = ROOT / "_site"
REPO = os.environ.get("GITHUB_REPOSITORY", "MakersAsylumPrograms/Physical-AI")
BRANCH = "main"

DEFAULT_PROGRAM = "Physical AI"
CATEGORIES = ["AI & sensing", "Assistive tech", "Health", "Environment", "Games & sport",
              "Robots & vehicles", "Badges & kits", "Tools & electronics", "Lights & art"]
IMAGE = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".heic"}
CONTAINS = [
    ("Code", r"\.(ino|py|cpp|c|h|js|ts|html|ipynb|rs)$"),
    ("CAD", r"\.(stl|step|stp|fcstd|f3d|dxf|3mf|scad)$"),
    ("Electronics", r"\.(sch|kicad_\w+|brd|gbr|fzz)$|(^|/)electronics/.*\.(png|jpe?g|pdf)$"),
    ("Docs", r"\.(pdf|docx?|pptx?)$"),
    ("Parts list", r"(^|/)[^/]*bom[^/]*\.(csv|xlsx?|md)$"),
]
BIG_FILE_MB = 25
FIELD = re.compile(r"^\s*[-*]?\s*\**(made by|program|category|date|live link)\**\s*:\**\s*(.*)$", re.I)


def clean(text):
    """Markdown to plain text, enough for a card."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[*_`]{1,3}(\S(?:.*?\S)?)[*_`]{1,3}", r"\1", text)
    return html.unescape(re.sub(r"\s+", " ", text)).strip()


def shorten(text, limit=220):
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0].rstrip(",.;:") + "…"


def read_readme(folder):
    """Return title, summary and the 'Field: value' lines from README.md."""
    readme = next((f for f in folder.iterdir() if f.is_file() and f.name.lower() == "readme.md"), None)
    info = {}
    if not readme:
        return info
    text = re.sub(r"<!--.*?-->", "", readme.read_text("utf-8", errors="replace"), flags=re.S)
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    paragraph = []
    for line in text.splitlines() + [""]:
        field = FIELD.match(line)
        if field:
            value = clean(field.group(2))
            if value:
                info[field.group(1).lower()] = value
        elif line.startswith("# ") and "title" not in info:
            info["title"] = clean(line[2:])
        elif line.strip() and not re.match(r"\s*(#|\||[-*_]{3,}\s*$)", line):
            paragraph.append(line)
            continue
        if paragraph and "summary" not in info:
            summary = clean(" ".join(paragraph))
            if summary:
                info["summary"] = shorten(summary)
        paragraph = []
    if info.get("title", "").lower() == "project name":
        del info["title"]
    return info


def last_changed(folder):
    try:
        return subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(folder)], cwd=ROOT,
                              capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def pick_cover(files):
    images = [f for f in files if f.suffix.lower() in IMAGE]
    named = [f for f in images if f.stem.lower() == "cover"]
    photos = [f for f in images if "photo" in str(f.parent).lower() or "image" in str(f.parent).lower()]
    return named + photos + images


def make_thumb(source, target):
    from PIL import Image, ImageOps
    try:
        import pillow_heif
        pillow_heif.register_heif_opener()
    except ImportError:
        pass
    image = ImageOps.exif_transpose(Image.open(source))
    if image.mode != "RGB":
        rgba = image.convert("RGBA")
        image = Image.new("RGB", rgba.size, "white")
        image.paste(rgba, mask=rgba.getchannel("A"))
    image.thumbnail((720, 720))
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, quality=80)


def read_projects(notes):
    cards = []
    folders = sorted(p for p in PROJECTS.iterdir() if p.is_dir() and p.name[0] not in "_.") if PROJECTS.exists() else []
    for folder in folders:
        files = sorted(f for f in folder.rglob("*") if f.is_file() and not f.is_symlink() and not f.name.startswith("."))
        real = [f for f in files if f.name.lower() != "readme.md"]
        names = [f.relative_to(folder).as_posix() for f in real]
        info = read_readme(folder)
        for f in files:
            size = f.stat().st_size / 1e6
            if size > BIG_FILE_MB:
                notes.append(f"{folder.name}: {f.name} is {size:.0f} MB. Put big videos on YouTube or Drive and link them.")
        if "summary" not in info:
            notes.append(f"{folder.name}: README.md has no description yet.")
        category = next((c for c in CATEGORIES if c.lower() == info.get("category", "").lower()), "")
        if info.get("category") and not category:
            notes.append(f"{folder.name}: category '{info['category']}' isn't on the list, so it was left out.")
        live = info.get("live link", "")
        card = {
            "title": info.get("title") or re.sub(r"[-_]+", " ", folder.name).strip(),
            "summary": info.get("summary", ""),
            "by": info.get("made by", ""),
            "program": info.get("program", DEFAULT_PROGRAM),
            "category": category,
            "contains": [n for n, rx in CONTAINS if any(re.search(rx, x, re.I) for x in names)],
            "updated": last_changed(folder),
            "url": f"https://github.com/{REPO}/tree/{BRANCH}/projects/{quote(folder.name)}",
            "live": live if re.match(r"https?://", live) else "",
            "_covers": pick_cover(files),
            "_slug": folder.name,
        }
        if not card["_covers"]:
            notes.append(f"{folder.name}: no photo yet.")
        cards.append(card)
    return cards


def main():
    notes = []
    folders = read_projects(notes)
    for note in notes:
        print(f"::warning::{note}" if os.environ.get("GITHUB_ACTIONS") else f"note: {note}")
    if "--check" in sys.argv:
        print(f"{len(folders)} project folders read.")
        return

    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(ROOT / "site", OUT)
    for number, card in enumerate(folders):
        card["cover"] = ""
        for source in card.pop("_covers"):
            name = f"covers/projects/{number}-{re.sub(r'[^a-z0-9]+', '-', card['_slug'].lower())}.jpg"
            try:
                make_thumb(source, OUT / name)
                card["cover"] = name
                break
            except Exception as error:  # a broken photo must not stop the whole site
                print(f"note: could not read {source.name}: {error}")
        del card["_slug"]

    data = {"repo": REPO, "branch": BRANCH, "categories": CATEGORIES, "projects": folders}
    (OUT / "projects.json").write_text(json.dumps(data, ensure_ascii=False), "utf-8")
    print(f"Built {len(folders)} project folders into {OUT.name}/")


if __name__ == "__main__":
    main()
