"""Generate topic pages and search metadata at build time. Keep public article paths stable."""
from datetime import date
from html import unescape
import re
from urllib.parse import urljoin

from markupsafe import escape
from mkdocs.structure.files import File, InclusionLevel

# The first element is the existing content folder, the second is the public slug.
TOPICS = {
    "Redteaming": ("red-teaming", "Red Teaming",
        "Browse red team research by platform, from identity and cloud services to containers and CI/CD. Each section links to the original lab notes.",
        "For a first investigation, start with [Field Notes](../field-notes.md). Each case pairs a question with sample evidence you can inspect locally."),
    "black-teaming": ("black-teaming", "Black Teaming",
        "Explore physical security through joint exercises with facilities and incident responders. Compare badge events, visitor records and digital access.",
        "Start with [what a badge event can prove](badge-and-door.md), then [run a joint tabletop](joint-tabletop.md). In each exercise, record what the evidence supports and what remains uncertain."),
    "social-engineering": ("social-engineering", "Social Engineering",
        "Read the elicitation series, recognize conversational pressure and investigate accidental disclosures with examples from visitor management and the help desk.",
        "Begin with [the first conversation](elicitation.md). For an incident already in progress, go straight to [investigating a disclosure](elicitation_08-investigation.md)."),
    "cheatsheets": ("cheatsheets", "Cheat Sheets",
        "Find concise security references for PowerShell, Kubernetes, networking and CI/CD. Use the index to jump directly to a topic.",
        "For a Windows investigation, pair the [PowerShell reference](powershell-cheatsheet.md) with [Benjamin Trapp’s incident response notes](https://benjitrapp.github.io/defenses/2023-10-22-PowerShell-RTR-Scripts/)."),
}
GUIDE = """---
title: MalDev and Malware Analysis
hide:
  - edit
---
# MalDev and Malware Analysis

What can a file tell you before it runs? Which observations require a lab?
These readings from [Benjamin Trapp](https://benjitrapp.github.io/about/) follow a sample from its file headers to its runtime behavior.

## Start with the file

[Read PE and ELF headers](https://benjitrapp.github.io/defenses/2026-06-23-pe-elf-headers/).
Compare the declared architecture, entry point and section layout. Keep a separate list of observations and hypotheses.
An unusual section is a reason to investigate. Its name alone cannot establish intent.

## Check the interpretation

[Assembly for malware analysts](https://benjitrapp.github.io/attacks/2026-06-23-assembly-for-malware-analysts/)
compares x86, x64 and ARM. Use the annotated examples to check which values a function reads and what it returns.
Write down which assumption about the file the example helps you test.

## Compare runtime evidence

[Inside a malware analysis lab](https://benjitrapp.github.io/transportable-detonation-chamber-lab/)
follows one sample through different monitoring tools.
Pair it with [Event Tracing for Windows](https://benjitrapp.github.io/defenses/2024-02-11-etw/)
to identify which provider recorded an event and where collection gaps could affect a conclusion.

For a separate exercise with synthetic evidence, [explore the field notes](../field-notes.md).
"""
TITLES = {
    "field-notes/": "Security Field Notes and Log Analysis Exercises",
    "black-teaming/badge-and-door/": "Physical Access Control Logs – What a Badge Event Can Prove",
    "social-engineering/elicitation/": "What Is Elicitation in Social Engineering? · Part 1",
    "cheatsheets/powershell-cheatsheet/": "PowerShell Cheat Sheet for Security Professionals",
    "cheatsheets/k8s-cheatsheet/": "Kubernetes Security Cheat Sheet",
}
DESCRIPTIONS = {
    "maldev/": "Follow a malware analysis reading path from PE and ELF headers through assembly to Windows event tracing and lab observations.",
    "": "Explore RaccoonWare’s security research, from red and black teaming to social engineering, malware development and hands-on log analysis.",
    "DISCLAIMER/": "Read the scope, responsibilities and authorization requirements for using RaccoonWare’s security research and lab material.",
    "field-notes/": "Replay eight investigations with synthetic logs. Compare timestamps, group membership and policy changes, then check your conclusions against the evidence.",
    "black-teaming/badge-and-door/": "Compare a badge grant, a door sensor and a workstation sign-in. Correct the clock offset and decide which claims the evidence can support.",
    "black-teaming/joint-tabletop/": "Plan a joint tabletop for facilities and the CSIRT. Agree on the rules, compare evidence and record what each team can verify.",
    "black-teaming/physical-access/tailgating/": "Review a simulated tailgating incident and distinguish a badge grant from physical entry. Check whether temporary access actually expired.",
    "black-teaming/elicitation-at-checkout/": "A visitor returns a pass. Has every permission expired? Compare the reception record with workspace access in a tabletop exercise.",
    "black-teaming/elicitation-tradecraft/": "Assess an authorized interview exercise, its boundaries and the evidence needed to evaluate how teams handle sensitive information.",
    "black-teaming/sabotage-and-insider-threat/": "Trace the history of sabotage and examine what it can teach incident responders about recognizing and assessing insider risk.",
    "social-engineering/elicitation/": "A correction over coffee can reveal a private detail. Learn what elicitation is and how to recognize the moment an ordinary conversation changes.",
    "social-engineering/elicitation_02-psychology/": "Why do people feel compelled to answer or correct a mistake? Examine the social cues that can make a disclosure feel like ordinary conversation.",
    "social-engineering/elicitation_03-techniques/": "Recognize 17 conversational patterns associated with elicitation and distinguish harmless small talk from requests that need a boundary.",
    "social-engineering/elicitation_04-rapport/": "Follow a change of subject and identify when a familiar conversation moves beyond what the other person is authorized to know.",
    "social-engineering/elicitation_04a-interview-lab/": "Run a structured debrief after an exercise. Separate what participants recall from what the available records can confirm.",
    "social-engineering/elicitation_05-aggregation/": "Use SQL to examine how separate disclosures fit together and assess what a recipient could infer from the combined information.",
    "social-engineering/elicitation_06-visitors/": "Follow a supplier visit beyond the front desk and review the responsibilities of the host, reception and the security team.",
    "social-engineering/elicitation_07-counter-elicitation/": "Practice responding to sensitive questions, pausing a conversation and referring requests to an approved channel.",
    "social-engineering/elicitation_08-investigation/": "Investigate a suspected disclosure by reconstructing events, identifying recipients and separating confirmed facts from assumptions.",
    "social-engineering/help-desk-recovery/": "Review a help desk impersonation scenario and examine the identity checks that protect account recovery.",
    "social-engineering/payment-change/": "Examine a payment change with two approvals and assess whether each reviewer independently verified the request.",
    "cheatsheets/powershell-cheatsheet/": "Look up PowerShell execution policies, language modes and command encoding. Includes a companion reference for Windows incident response.",
    "cheatsheets/k8s-cheatsheet/": "Review Kubernetes command examples and terminology when interpreting suspicious cluster activity in a security lab.",
}


def on_files(files, config):
    for folder, (slug, name, intro, start) in TOPICS.items():
        path = f"{slug}/index.md"
        if files.get_file_from_path(path):
            raise ValueError(f"Existing topic page at {path}, remove it from the generated index.")
        content = f"---\ntopic: {folder}\n---\n# {name}\n\n{intro}\n\n{start}\n"
        files.append(File.generated(config, path, content=content, inclusion=InclusionLevel.NOT_IN_NAV))
    if not files.get_file_from_path("maldev/index.md"):
        files.append(File.generated(config, "maldev/index.md", content=GUIDE, inclusion=InclusionLevel.NOT_IN_NAV))
    if not files.get_file_from_path("robots.txt"):
        files.append(File.generated(config, "robots.txt", content=(
            "User-agent: *\nAllow: /\n\nSitemap: " + urljoin(config.site_url, "sitemap.xml") + "\n"
        )))


def on_nav(nav, **kwargs):
    # The new indexes are outside the article tree, so counters and previous/next stay intact.
    for slug, title, *_ in TOPICS.values():
        group = next((node for node in nav if node.title == title), None)
        if not group or not group.is_section:
            raise ValueError(f"Missing topic directory for {slug}")


def plain(value):
    return " ".join(unescape(re.sub(r"<[^>]*>", "", str(value))).split())


def describe(page, title):
    if page.meta.get("description"):
        return plain(page.meta["description"])
    if page.url in DESCRIPTIONS:
        return DESCRIPTIONS[page.url]
    if page.meta.get("topic"):
        return TOPICS[page.meta["topic"]][2]
    # Avoid snippets made from code blocks, command output or an entire table of contents.
    headings = [plain(h) for h in re.findall(r"<h[23][^>]*>(.*?)</h[23]>", page.content, re.S)]
    parts = []
    for label in headings:
        if label.lower() in {"summary", "references", "introduction", "overview", "tools", "table of contents"}:
            continue
        if label not in parts and 3 < len(label) < 70 and len(", ".join(parts + [label])) < 140 - len(title):
            parts.append(label)
        if len(parts) == 3:
            break
    if len(parts) > 1:
        labels = ", ".join(parts[:-1]) + " and " + parts[-1]
        return f"{title}. Topics include {labels}."
    if parts:
        return f"{title}. Find the section on {parts[0]} in the RaccoonWare reference library."
    section = next(iter(page.ancestors), None)
    label = section.title if section else "security research"
    return f"{title}. Read the {label} notes in RaccoonWare’s security research library."


def on_page_content(html, page, **kwargs):
    # Resolve legacy GitHub anchors only when the normalized ID has a unique match.
    anchors = re.findall(r' id="([^"]+)"', html)
    def key(value):
        return re.sub(r"[-_]+", "-", value.lower()).strip("-")
    def fix(match):
        fragment = match[1]
        if fragment in anchors:
            return match[0]
        matches = [a for a in anchors if key(a) == key(fragment)]
        return f'href="#{matches[0]}"' if len(matches) == 1 else match[0]
    return re.sub(r'href="#([a-zA-Z0-9_-]+)"', fix, html)


def on_page_markdown(markdown, page, config, **kwargs):
    # MkDocs otherwise publishes the deploy date as lastmod, even for unchanged pages.
    # A shallow Pages checkout does not provide authoritative per-article history.
    value = page.meta.get("updated") or page.meta.get("date_modified")
    page.seo_updated = date.fromisoformat(str(value)[:10]).isoformat() if value else ""
    return markdown


def on_page_context(context, page, config, nav):
    home = config.site_url
    topic = page.meta.get("topic")
    folder = topic or page.file.src_uri.partition("/")[0]
    section = TOPICS.get(folder)
    title = plain(page.meta.get("seo_title") or TITLES.get(page.url) or page.title)
    if page.is_homepage:
        title = "RaccoonWare | Red Teaming, Black Teaming & MalDev"
    elif topic:
        title += " – Guides and References" if topic == "cheatsheets" else " – Research and Case Studies"
    elif folder == "cheatsheets" and "cheat sheet" not in title.lower():
        title += " Cheat Sheet"
    summary = describe(page, title)
    # Material interpolates the description without an escaping filter.
    page.meta["description"] = escape(summary)
    company = {"@type": "Organization", "name": config.site_name, "url": home,
               "logo": urljoin(home, "assets/rw/logo.webp"), "sameAs": ["https://github.com/the-RaccoonWare"]}
    article = bool(section and not topic) or page.url == "field-notes/"
    kind = "WebSite" if page.is_homepage else "CollectionPage" if topic or page.url == "maldev/" else "BlogPosting" if article else "WebPage"
    artwork = {"black-teaming": "badge-reader", "maldev": "tdc"}
    default_image = "assets/rw/" + artwork.get(folder, "logo") + ".webp"
    if topic or page.url in ("maldev/", "field-notes/"):
        default_image = "assets/rw/topics/" + page.url.rstrip("/") + ".webp"
    image = urljoin(home, page.meta.get("image", default_image))
    item = {"@type": kind, "name": config.site_name if page.is_homepage else title,
            "url": page.canonical_url, "description": summary, "image": image, "publisher": company}
    if article:
        item.update(headline=title, author=company, mainEntityOfPage=page.canonical_url)
        if page.seo_updated:
            item["dateModified"] = page.seo_updated
        if page.meta.get("date"):
            item["datePublished"] = str(page.meta["date"])
    graph = [item]
    if not page.is_homepage:
        trail = [(config.site_name, home)]
        if section and not topic:
            trail.append((section[1], urljoin(home, section[0] + "/")))
        trail.append((plain(page.title), page.canonical_url))
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": name, "item": url}
            for i, (name, url) in enumerate(trail, 1)
        ]})
    context["seo"] = dict(title=title, article=article, image=image, summary=summary,
                          schema={"@context": "https://schema.org", "@graph": graph})
    return context
