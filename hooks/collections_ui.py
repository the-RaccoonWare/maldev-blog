"""Build the six landing pages from MkDocs navigation and existing reading lists."""
from html import unescape
import re
from xml.etree import ElementTree as ET

from mkdocs.utils import get_relative_url

# Display data only. Articles, counts, nested section names and URLs come from the build.
LANDINGS = {
    "black-teaming": ("Black", "Teaming", "fingerprint", "Physical security",
        "What happens between a badge swipe and a sign-in? Follow the evidence from the front desk to the incident response team.",
        "Explore badge events", "black-teaming/badge-and-door/", "Browse by topic", "articles"),
    "red-teaming": ("Red", "Teaming", "radar", "Research library",
        "Explore lab notes on identity, infrastructure and application security. Start with a case or jump straight to a platform.",
        "Open Field Notes", "field-notes/", "Browse by platform", "articles"),
    "social-engineering": ("Social", "Engineering", "forum-outline", "Elicitation series",
        "When does small talk turn into a disclosure? Follow a conversation from the first correction to the evidence it leaves behind.",
        "Read part one", "social-engineering/elicitation/", "Explore the series", "articles"),
    "maldev": ("Mal", "Dev", "chip", "Malware analysis",
        "What can a file tell you before it runs? Follow a sample from its headers to the events it produces in a lab.",
        "Start with file headers", None, "Reading path", "readings"),
    "cheatsheets": ("Cheat", "Sheets", "console", "Quick reference",
        "Look up a tool, a platform or a command. Keep the references you use most within reach during a lab session.",
        "Open PowerShell", "cheatsheets/powershell-cheatsheet/", "Find a reference", "references"),
    "field-notes": ("Field", "Notes", "notebook-outline", "Case studies",
        "Replay eight investigations with synthetic logs. Compare timestamps, test a hypothesis and check the result against the evidence.",
        "Replay the samples", "#replay-the-samples", "Choose a case", "cases"),
}

# Only the flat directories need an editorial grouping. Unlisted pages stay discoverable.
GROUPS = {
    "social-engineering": [
        ("The conversation", "chat-outline", ["elicitation", "elicitation_02-psychology",
            "elicitation_03-techniques", "elicitation_04-rapport"]),
        ("Interviews & evidence", "waveform", ["elicitation_04a-interview-lab",
            "elicitation_05-aggregation", "elicitation_06-visitors"]),
        ("Response & cases", "shield-check-outline", ["elicitation_07-counter-elicitation",
            "elicitation_08-investigation", "help-desk-recovery", "payment-change"]),
    ],
    "cheatsheets": [
        ("Windows & identity", "monitor", ["powershell-cheatsheet", "mimikatz-cheatsheet",
            "hash-cracking", "escape-breakout"]),
        ("Networking", "lan", ["network-discovery", "netexec-cheatsheet",
            "shell-bind-cheatsheet", "shell-reverse-cheatsheet"]),
        ("Tools & platforms", "cube-outline", ["k8s-cheatsheet", "source-code-management-ci",
            "miscellaneous-tricks"]),
    ],
}
SHORT = {
    "physical-access/tailgating": "Tailgating and residual access",
    "elicitation-at-checkout": "What does “closed” mean?",
    "elicitation-tradecraft": "Elicitation in field interviews",
    "joint-tabletop": "A joint exercise with the CSIRT",
    "sabotage-and-insider-threat": "From sabotage to insider threats",
    "powershell-cheatsheet": "PowerShell", "netexec-cheatsheet": "NetExec (nxc)",
    "source-code-management-ci": "Source control and CI/CD", "k8s-cheatsheet": "Kubernetes",
}
ICONS = {"Physical Access": "card-account-details-outline", "Elicitation": "forum-outline",
         "Exercises & Cases": "folder-multiple-outline"}


def entries(items, page, path=""):
    for item in items:
        if item.is_section:
            yield from entries(item.children, page, path + " " + item.title)
        elif item.is_page:
            key = item.url.partition("/")[2].rstrip("/")
            title = unescape(item.title)
            label = title.removeprefix("Active Directory - ")
            if title.startswith("Elicitation ") and page.meta["topic"] == "social-engineering":
                label = title.split(" · ")[-1]
            yield dict(key=key, title=SHORT.get(key, label), full=title, scope=path,
                       url=get_relative_url(item.url, page.url))


def directory(nav, page, slug):
    items = next(group.children for group in nav if group.is_section and group.title == page.title)
    cards = []
    remaining = {}
    for item in items:
        if item.is_section:
            rows = list(entries(item.children, page))
            cards.append(dict(name=item.title, icon=ICONS.get(item.title), rows=rows))
        else:
            for row in entries([item], page):
                remaining[row["key"]] = row
    for name, icon, keys in GROUPS.get(slug, []):
        rows = [remaining.pop(key) for key in keys if key in remaining]
        if rows:
            cards.append(dict(name=name, icon=icon, rows=rows))
    if remaining:
        cards.append(dict(name="More reading", icon="book-open-outline", rows=list(remaining.values())))
    if slug == "red-teaming":
        cards.sort(key=lambda c: {"Active Directory": 0, "Cloud": 1}.get(c["name"], 2))
    return cards


def reading_lists(page, slug):
    # The guide and the exercises are authored as Markdown. Keep their heading
    # fragments, explanatory text, exercise downloads and secondary links.
    guide = slug == "maldev"
    names = (["File structure", "Assembly", "Runtime evidence"] if guide else
             ["Active Directory", "Endpoints", "Network & apps"])
    icons = (["file-code-outline", "code-braces", "pulse"] if guide else
             ["lan", "monitor", "access-point"])
    sections = re.split(r"(?=<h2\b)", page.content)
    cards = []
    for section, name, icon in zip(sections[1:], names, icons):
        heading, body = section.split("</h2>", 1)
        anchor = ET.fromstring(heading + "</h2>").get("id")
        if guide:
            body, _, extra = body.strip().partition("</p>")
            body += "</p>"
        fragment = ET.fromstring("<div>" + body + "</div>")
        rows = [dict(title=a.text, url=a.get("href"), note=None if guide else (a.tail or "").strip())
                for a in fragment.iter("a")]
        cards.append(dict(name=name, icon=icon, anchor=anchor, rows=rows,
                          guide_html=body if guide else None))
    rest = "".join(sections[1 + len(cards):])
    if guide:
        rest = sections[0].split("</h1>")[-1] + extra + rest
    return cards, rest


def on_page_context(context, page, config, nav):
    slug = page.url.rstrip("/")
    if slug not in LANDINGS:
        return context
    first, last, icon, label, intro, action, target, heading, unit = LANDINGS[slug]
    if page.meta.get("topic"):
        cards = directory(nav, page, slug)
        rest = page.content.split("</p>", 1)[-1]
    else:
        cards, rest = reading_lists(page, slug)
    if not target:
        target = cards[0]["rows"][0]["url"]
    elif not target.startswith("#"):
        target = get_relative_url(target, page.url)
    following = list(LANDINGS)[(list(LANDINGS).index(slug) + 1) % len(LANDINGS)]
    context["collection"] = dict(slug=slug, first=first, last=last, icon=icon, label=label,
        intro=intro, action=action, target=target, heading=heading, unit=unit,
        anchor=page.toc.items[0].id, cards=cards, rest=rest,
        total=sum(len(c["rows"]) for c in cards), following=following,
        next_label=" ".join(LANDINGS[following][:2]) if following != "maldev" else "MalDev",
        next_icon=LANDINGS[following][2])
    return context
