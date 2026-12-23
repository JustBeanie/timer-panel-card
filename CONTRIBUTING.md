# Contributing

Documentation corrections and focused improvements are welcome. Use the
[bug report form](https://github.com/JustBeanie/timer-panel-card/issues/new?template=bug_report.yml)
for problems, or describe the task you want to accomplish in a
[feature request](https://github.com/JustBeanie/timer-panel-card/issues/new?template=feature_request.yml).

## Project layout

| Path | Purpose |
| --- | --- |
| `dist/timer-panel-card.js` | Both the source and installable card. Edit this file directly. |
| `hacs.json` | HACS display name, filename, and minimum HA version. |
| `examples/` | Complete card configurations for users to copy. |
| `docs/` | Images and links for guides in the [project wiki](https://github.com/JustBeanie/timer-panel-card/wiki). |
| `scripts/check-release.mjs` | Distribution filename, version, and changelog checks. |
| `.github/workflows/` | HACS validation and release publishing. |

## Making a change

1. Fork the repository and create a branch from `main`.
2. Make a focused change. Update relevant documentation and add a note under **Unreleased**
   in the changelog. The maintainer assigns release versions.
3. With Node.js 24 installed, run:

   ```sh
   node --check dist/timer-panel-card.js
   node scripts/check-release.mjs
   git diff --check
   ```

There is no `npm install` or build step. For documentation changes in the [project wiki](https://github.com/JustBeanie/timer-panel-card/wiki), check links and
paste changed card examples into Home Assistant's card editor with your own entity IDs.
Do not include personal dashboard configuration or credentials in the PR.

## Checking a card change

Use a test dashboard and timer helper. Follow the [manual resource installation steps](https://github.com/JustBeanie/timer-panel-card/wiki/Troubleshooting#manual-resource-installation)
to load your edited JS, using a fresh resource URL query string after each change. Keep one
resource registration; an existing HACS copy can otherwise mask your changes.

Check idle, active, paused, canceled, and finished timer states; a missing timer; header click
and keyboard activation; button targets; and light/dark themes at phone and desktop widths.
Check the browser console for errors. If a behavior was not tested, say so in the PR.

Open a PR describing the problem, resulting behavior, and checks you ran. GitHub runs package
and HACS validation. See [Publishing](https://github.com/JustBeanie/timer-panel-card/wiki/Publishing) for maintainer release instructions.

## Using AI tools

You're welcome to use AI assistants, code completion, or any other tools to
help write your contribution. Disclosure is optional. You are responsible for
everything you submit: make sure you understand it, that it's tested, and that
you have the right to contribute it. Contributions are reviewed on quality,
not on how they were produced.

A few limits keep reviews sane:

- One focused change per pull request. For anything large, open an issue
  first so we can agree on the approach, then send it in reviewable pieces.
- Be ready to explain every change and why it's needed.
- Don't touch unrelated code, reformat files you didn't change, or weaken
  tests to make them pass.
- Automated pull requests, issues, and comments need a human who has read
  them.

Oversized or unexplained changes may be closed without a full review.

## Code of Conduct

Everyone taking part in this project is expected to follow the
[Code of Conduct](CODE_OF_CONDUCT.md).

## Preview the documentation

From the repository root, run these commands in a Python virtual environment.

```sh
python -m pip install -r requirements-docs.txt
python -m mkdocs serve
```

Open http://127.0.0.1:8000/ and try the 15-second preset. Check the guides with
`python -m mkdocs build --strict`. The site builds from `docs/` and uses the
actual card in `dist/` and YAML files in `examples/`. The GitHub wiki is a
separate copy. Edits to it do not change the site.

The Documentation workflow checks pull requests. To publish from main,
select **GitHub Actions** under **Settings > Pages > Build and deployment**
before merging. A manual workflow run on main also deploys the site.
