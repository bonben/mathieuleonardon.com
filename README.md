# mathieuleonardon.com

Personal website of Mathieu Léonardon. Built like the BRAIN team site
([brain-bzh/brain-bzh.github.io](https://github.com/brain-bzh/brain-bzh.github.io), prototype by Jonathan Lys), from
which the layout, the style sheet and the HAL pipeline are taken: Jekyll with the al-folio gems, a hand-written home
page, and a Publications page generated from HAL.

## Updating

- `index.html`: home page (biography, projects, selected publications, HDR, contact).
- `_data/phd.yml`: current and former PhD students.
- `python3 scripts/update_hal.py`: refreshes `_bibliography/papers.bib` and `data/hal-publications.json` from HAL
  (author set in `data/hal-author.json`, topics in `_data/themes.json`, venue badges in `data/featured-venues.json`).
  A weekly GitHub action proposes the refresh as a pull request.
- `assets/files/`: CV (compiled from the `CV` repository), HDR manuscript and slides.

## Local build

```sh
bundle config set --local path vendor/bundle
bundle install
bundle exec jekyll build   # or: bundle exec jekyll serve
```

Without Node, the terser minifier does not write `assets/site.js` and `assets/js/bibsearch.js`: copy them by hand
into `_site/` to test locally. GitHub Actions has Node, so the deployed site is not affected.

## Deployment

`.github/workflows/deploy.yml` builds and publishes to GitHub Pages on every push to `main`.
