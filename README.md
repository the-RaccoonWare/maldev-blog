# RaccoonWare | Red Teaming & MalDev

[![RaccoonWare animated logo](docs/assets/rw/logo.gif)](https://raccoonwa.re/)

[**Read the blog ↗**](https://raccoonwa.re/) · [Browse topics](https://raccoonwa.re/#topics) · [Field Notes](https://raccoonwa.re/field-notes/) · [Disclaimer](https://raccoonwa.re/DISCLAIMER/)

[![Build blog](https://github.com/the-RaccoonWare/maldev-blog/actions/workflows/mkdocs-build.yml/badge.svg?branch=main)](https://github.com/the-RaccoonWare/maldev-blog/actions/workflows/mkdocs-build.yml)

RaccoonWare is a collection of security research notes, lab experiments and cheat sheets.
Use the [website](https://raccoonwa.re/) to search across articles, or browse the Markdown files here on GitHub.

| Topic | On the blog | On GitHub |
| --- | --- | --- |
| Red Teaming | [Browse notes](https://raccoonwa.re/#redteaming) | [docs/Redteaming](docs/Redteaming/) |
| MalDev | [Coming soon](https://raccoonwa.re/#maldev) | — |
| Cheat Sheets | [Browse references](https://raccoonwa.re/#cheatsheets) | [docs/cheatsheets](docs/cheatsheets/) |
| Social Engineering | [Browse cases](https://raccoonwa.re/#social-engineering) | [docs/social-engineering](docs/social-engineering/) |
| Black Teaming | [Browse exercises](https://raccoonwa.re/#black-teaming) | [docs/black-teaming](docs/black-teaming/) |

## Preview locally

From the repository root, activate a Python virtual environment and run the following commands.

```sh
python -m pip install mkdocs-material mkdocs-git-revision-date-localized-plugin
python -m mkdocs serve
```

Open the local URL printed by MkDocs. Changes to Markdown, templates and styles appear on reload.

## Edit the blog

- Add Markdown files to the topic folders above. The homepage builds its lists and counts from the MkDocs navigation.
- Edit the [homepage text](docs/README.md), [template](overrides/home.html) or [stylesheet](docs/custom.css) to change the landing page.
- Keep the [animated logo](docs/assets/rw/logo.gif) and [static alternative](docs/assets/rw/logo.webp) together. Browsers that request reduced motion use the static image.

The [build workflow](https://github.com/the-RaccoonWare/maldev-blog/actions/workflows/mkdocs-build.yml) publishes changes from `main` to `gh-pages`.

## Field Notes

[Field Notes](docs/field-notes.md) links to the eight investigations. Six Markdown fragments under [field-notes/sections](field-notes/sections/) are included before the references in existing articles at build time. Two pages live under [methodology](docs/Redteaming/methodology/). Edit the fragments directly. The original article URLs stay unchanged.

The [notes hook](hooks/notes.py) builds a ZIP from the synthetic JSONL inputs, expected TSV output and test script. To verify the samples locally, run `sh field-notes/lab/check.sh` with jq 1.7 and diff installed. The [navigation hook](hooks/navigation.py) groups the Markdown files for both the menu and the homepage. New articles are included automatically.

## Credits

The collection draws on [Internal All The Things](https://github.com/swisskyrepo/InternalAllTheThings) by Swissky and its contributors.
The site uses [Material for MkDocs](https://github.com/squidfunk/mkdocs-material) and bundles Space Grotesk under the [SIL Open Font License](docs/assets/rw/OFL.txt).
