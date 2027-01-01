"""Group the existing Markdown files without changing public URLs."""
from pathlib import PurePosixPath

LABELS = {
    "Redteaming": "Red Teaming", "TTPs": "Tactics & Techniques",
    "active-directory": "Active Directory", "CI-CD & DevOps": "CI/CD & DevOps",
    "command-control": "Command & Control", "cheatsheets": "Cheat Sheets",
    "maldev": "MalDev", "aws": "AWS", "ibm": "IBM Cloud", "CVE": "CVEs",
    "access": "Initial Access", "escalation": "Privilege Escalation",
    "evasion": "Defense Evasion",
}
ORDER = ["README.md", "field-notes.md", "Red Teaming", "MalDev", "Cheat Sheets",
         "Social Engineering", "Black Teaming", "Tactics & Techniques",
         "Active Directory", "Cloud", "Containers",
         "CI/CD & DevOps", "Databases", "Command & Control", "Methodology",
         "Physical Access", "Elicitation", "Exercises & Cases", "DISCLAIMER.md"]

BLACK_TEAMING = {
    "badge-and-door.md": "Physical Access",
    "elicitation-at-checkout.md": "Elicitation",
    "elicitation-tradecraft.md": "Elicitation",
    "joint-tabletop.md": "Exercises & Cases",
    "sabotage-and-insider-threat.md": "Exercises & Cases",
}


def categories(path):
    *folders, filename = PurePosixPath(path).parts
    if folders == ["Redteaming", "TTPs", "lateral movement", "pivoting"]:
        folders.pop()
    labels = [LABELS.get(f, f.replace("-", " ").title()) for f in folders]
    if folders == ["black-teaming"] and filename in BLACK_TEAMING:
        labels.append(BLACK_TEAMING[filename])
    if folders == ["Redteaming", "active-directory"]:
        prefix = filename.split("-")[0]
        labels.append({
            "kerberos": "Kerberos", "hash": "Authentication", "pwd": "Credentials",
            "internal": "Network Services", "deployment": "Deployment",
            "trust": "Trusts",
        }.get(prefix, "Directory Services"))
        if filename.startswith("ad-roasting-"):
            labels[-1] = "Kerberos"
    return labels


def render(tree):
    def order(name):
        rank = ORDER.index(name) if name in ORDER else len(ORDER) - 1
        if name == "DISCLAIMER.md":
            rank = len(ORDER)
        return rank, name.casefold()

    result = []
    for name in sorted(tree, key=order):
        value = tree[name]
        if isinstance(value, dict):
            result.append({name: render(value)})
        elif value == "DISCLAIMER.md":
            result.append({"Disclaimer": value})
        else:
            result.append(value)
    return result


def on_files(files, config):
    tree = {}
    for file in files.documentation_pages():
        if file.inclusion.is_in_nav():
            group = tree
            for label in categories(file.src_uri):
                group = group.setdefault(label, {})
            group[PurePosixPath(file.src_uri).name] = file.src_uri
    config.nav = render(tree)


def on_page_content(html, page, **kwargs):
    # Material uses typeset.title in the menu without changing H1, search or SEO.
    if page.file.src_uri.startswith("Redteaming/active-directory/"):
        title = page.title.removeprefix("Active Directory - ")
        if title != page.title:
            page.typeset = {"title": title}
