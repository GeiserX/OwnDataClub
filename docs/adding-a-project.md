# Adding a project

A project needs three things: an entry in the list, a page and a screenshot.

1. Add an entry to `assets/js/projects.js`. Copy an existing entry and change each field:
   - `slug`: the folder name, in lower case, such as `vpn-bypass`.
   - `runs`: where it runs, from `Docker`, `macOS` and `Browser`. The home page filters on it.
   - `accent`: the project's colour, as a hex value. Pick one that differs from the colours already in the list.
   - `tagline` and `summary`: one line and one or two sentences, true to the project's README.
   - `repo`, `docs` and `site`: the links. Set `site` to `null` when there is no hosted instance.
2. Copy `templates/project.html` to `projects/<slug>/index.html` and replace every `{{FIELD}}`. Take each feature, requirement and command from the project's own README.
3. Save a screenshot as `assets/img/projects/<slug>.jpg`, 1400 px wide. On macOS: `sips -s format jpeg -s formatOptions 82 --resampleWidth 1400 shot.png --out assets/img/projects/<slug>.jpg`.
4. Add a link to the new page in the `<noscript>` list of `index.html` and of `projects/index.html`. Visitors without JavaScript see that list.
5. Run `python3 .github/scripts/check-site.py`. It fails when the list and the pages do not match, when a link or image is missing, or when a placeholder is left in the page, or when a `<noscript>` list misses a project.

The home page and the project index read the list, so they show the new project with no other change.
