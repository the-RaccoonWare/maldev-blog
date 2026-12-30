"""Include short, independently editable notes in the existing articles."""
from io import BytesIO
from pathlib import Path
from posixpath import dirname, relpath
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from mkdocs.structure.files import File

ROOT = Path(__file__).resolve().parents[1] / "field-notes"
SAMPLES = "assets/field-notes.zip"
NOTES = {
    "active-directory/ad-integrated-dns.md": "dns",
    "TTPs/persistence/windows-persistence.md": "tasks",
    "TTPs/persistence/linux-persistence.md": "units",
    "active-directory/ad-adds-group-policy-objects.md": "policy",
    "active-directory/ad-adds-groups.md": "groups",
    "TTPs/evasion/proxy-bypass.md": "proxy",
    "methodology/backup-credential-exposure.md": "recovery",
    "methodology/runtime-data-integrity.md": "results",
}


def on_files(files, config):
    # Only ship the fixtures referenced by published notes.
    data = BytesIO()
    names = [name + ext for name in NOTES.values() for ext in (".jsonl", ".tsv")]
    with ZipFile(data, "w") as archive:
        for name in ["check.sh", *names]:
            content = (ROOT / "lab" / name).read_bytes()
            archive.writestr(ZipInfo("lab/" + name), content, compress_type=ZIP_DEFLATED)
    files.append(File.generated(config, SAMPLES, content=data.getvalue()))


def on_page_markdown(markdown, page, **kwargs):
    path = page.file.src_uri
    key = path.removeprefix("Redteaming/")
    if key not in NOTES:
        return markdown
    sample = NOTES[key]
    folder = dirname(path)
    links = (f"[All field notes]({relpath('field-notes.md', folder)}) · "
             f"[Download samples]({relpath(SAMPLES, folder)}) · `{sample}.jsonl`")
    if key.startswith("methodology/"):
        return markdown.rstrip() + "\n\n" + links + "\n"
    section = (ROOT / "sections" / Path(key).name).read_text(encoding="utf-8").strip()
    # Each note has its own H1 on GitHub. Nest its headings in the host article.
    blocks = section.split("```")
    for i in range(0, len(blocks), 2):
        blocks[i] = "\n".join("#" + line if line.startswith("#") else line
                              for line in blocks[i].split("\n"))
    section = "```".join(blocks)
    body, heading, rest = markdown.rpartition("\n## References")
    if not heading:
        body, rest = markdown, ""
    return f"{body.rstrip()}\n\n{section}\n\n{links}\n{heading}{rest}"
