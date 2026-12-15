"""Build a self-contained static notebook from approved local content."""
import argparse
import json
import shutil
from html import escape
from pathlib import Path
from string import Template
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
TYPES = {"home", "projects", "academic", "contact"}


def template(name, **values):
    source = (ROOT / "templates" / f"{name}.html").read_text(encoding="utf-8")
    return Template(source).substitute(values)


def label(record, key):
    value = record[key]
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Expected text in {key}")
    return escape(value)


def render_entry(entry, base, stage, image_id):
    image = ""
    if "image" in entry:
        path = Path(entry["image"])
        source = (base / path).resolve()
        suffix = source.suffix.lower()
        if path.is_absolute() or not source.is_relative_to(base) or suffix not in {".jpg", ".jpeg", ".webp", ".png"}:
            raise ValueError("Use a local raster image inside the configuration directory")
        name = f"art-{image_id}{suffix}"
        shutil.copyfile(source, stage / name)
        image = f'<img src="{name}" alt="{label(entry, "alt")}">'
    return f'<article>{image}<h3>{label(entry, "heading")}</h3><p>{label(entry, "body")}</p></article>'


def build(config, output):
    data = json.loads(config.read_text(encoding="utf-8"))
    if data["theme"] not in {"rose", "cafe", "forest"} or not data["sections"]:
        raise ValueError("Choose a supported theme and at least one section")
    if output.exists():
        raise FileExistsError(f"Choose a new output directory: {output}")
    tabs, pages = [], []
    with TemporaryDirectory(dir=output.parent) as temp:
        stage = Path(temp) / "site"
        stage.mkdir()
        for index, section in enumerate(data["sections"], 1):
            kind = section["type"]
            if kind not in TYPES:
                raise ValueError(f"Unknown section type: {kind}")
            page_id = f"{kind}-{index}"
            title = label(section, "title")
            tabs.append(f'<a href="#{page_id}">{title}</a>')
            entries = [render_entry(entry, config.resolve().parent, stage, f"{index}-{i}")
                       for i, entry in enumerate(section["entries"])]
            pages.append(template(kind, id=page_id, title=title, entries="".join(entries)))
        html = template("notebook", title=label(data, "title"), theme=data["theme"],
                        tabs="".join(tabs), pages="".join(pages))
        (stage / "index.html").write_text(html, encoding="utf-8")
        for name in ("style.css", "tabs.js"):
            shutil.copyfile(ROOT / "components" / name, stage / name)
        stage.rename(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(args.config, args.output)
    print(f"Built {args.output / 'index.html'}")
