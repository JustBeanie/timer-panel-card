"""Build the preview and snippets from the same files people install."""

from pathlib import Path

from mkdocs.structure.files import File

ROOT = Path(__file__).resolve().parents[1]


def on_files(files, config):
    source = ROOT / "dist" / "timer-panel-card.js"
    files.append(File.generated(config, source.name, abs_src_path=str(source)))


def on_page_markdown(markdown, page, **kwargs):
    if page.file.src_uri != "examples.md":
        return markdown
    sections = []
    for slug, title in [
        ("kitchen-timer", "Kitchen timer"),
        ("tv-sleep-timer", "TV sleep timer"),
        ("extractor-fan", "Extractor fan"),
    ]:
        code = (ROOT / "examples" / f"{slug}.yaml").read_text(encoding="utf-8")
        sections.append(f"## {title}\n\n```yaml\n{code.rstrip()}\n```")
    return markdown.replace("<!-- card-examples -->", "\n\n".join(sections))
