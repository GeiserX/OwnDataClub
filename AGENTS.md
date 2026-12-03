# OwnDataClub

The website of owndata.club: plain HTML, CSS and a little JavaScript, served by GitHub Pages. There is no build step.

## Layout

- `index.html`: the temporary home page. It sends visitors to `options/` until a home page direction is picked.
- `options/a/` to `options/d/`: four home page directions. `options/index.html` compares them, with screenshots in `options/shots/`.
- `about/`: the about page.
- `projects/`: the project index, and one folder per project built from `templates/project.html`.
- `assets/js/projects.js`: the one list of projects. Every home page option and the project index read it.
- `assets/css/base.css`: fonts, colours, the shared header and footer, and the product and about page styles.
- `assets/brand/`, `assets/fonts/`, `assets/img/projects/`: logos, self-hosted fonts and project screenshots.

## Rules

- Keep every link and asset path relative. The site must work under `/OwnDataClub/` on github.io and at the root of owndata.club.
- Load nothing from another server: no CDN, web font service, analytics or live API call.
- Every claim on a project page must match that project's own README. Do not invent numbers.
- Adding a project: follow `docs/adding-a-project.md`.
- Before you push, run `python3 .github/scripts/check-site.py`. CI runs it too.
