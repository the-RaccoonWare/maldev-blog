# RaccoonWare | Red Teaming & MalDev

[![RaccoonWare animated logo](docs/assets/rw/logo.gif)](https://the-raccoonware.github.io/maldev-blog/)

[**Read the blog ↗**](https://the-raccoonware.github.io/maldev-blog/) · [Browse topics](https://the-raccoonware.github.io/maldev-blog/#topics) · [Disclaimer](https://the-raccoonware.github.io/maldev-blog/DISCLAIMER/)

[![Build blog](https://github.com/the-RaccoonWare/maldev-blog/actions/workflows/mkdocs-build.yml/badge.svg?branch=main)](https://github.com/the-RaccoonWare/maldev-blog/actions/workflows/mkdocs-build.yml)

RaccoonWare is a collection of security research notes, lab experiments and cheat sheets.
Use the [website](https://the-raccoonware.github.io/maldev-blog/) to search across articles, or browse the Markdown files here on GitHub.

| Topic | On the blog | On GitHub |
| --- | --- | --- |
| Red Teaming | [Browse notes](https://the-raccoonware.github.io/maldev-blog/#redteaming) | [docs/Redteaming](docs/Redteaming/) |
| MalDev | [Browse lab notes](https://the-raccoonware.github.io/maldev-blog/#maldev) | [docs/maldev](docs/maldev/) |
| Cheat Sheets | [Browse references](https://the-raccoonware.github.io/maldev-blog/#cheatsheets) | [docs/cheatsheets](docs/cheatsheets/) |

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

## Credits

The collection draws on [Internal All The Things](https://github.com/swisskyrepo/InternalAllTheThings) by Swissky and its contributors.
The site uses [Material for MkDocs](https://github.com/squidfunk/mkdocs-material) and bundles Space Grotesk under the [SIL Open Font License](docs/assets/rw/OFL.txt).
