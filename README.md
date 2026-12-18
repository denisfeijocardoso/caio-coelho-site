# Caio Coelho — academic website demonstration

A static academic profile inspired by the organization of AcademicPages, with an original responsive layout. The demonstration uses publicly available information and is intended for Dr. Caio Coelho's review before publication under his own account.

## Preview

Open `index.html` in a browser, or run `python -m http.server 8000` from this directory and visit `http://localhost:8000`.

## Update content

- The generated pages are `index.html`, `research.html`, `publications.html`, `teaching.html`, `cv.html` and `sources.html`.
- `build_site.py` contains page text and the shared HTML templates. Edit it, then run `python build_site.py` to regenerate the static pages. The script uses only the Python standard library.
- Update `assets/publications.json` to add or correct bibliography records. Each entry has title, year, date, venue, DOI, type, authors, and open-access status. The bibliography was collected from OpenAlex and Crossref on 18 December 2026. The full record list should be reviewed before the definitive site is published.
- `assets/style.css` and `assets/site.js` define presentation and publication search.
- Replace `assets/caio-coelho.jpg` with a current authorized portrait if desired. The prototype uses the portrait from the archived institutional site.

## Publish with GitHub Pages

1. Push this directory to a public GitHub repository.
2. Open the repository's Settings → Pages.
3. Choose **Deploy from a branch**, then `main` and `/(root)`.
4. Save. GitHub will publish the site at the URL displayed in Settings → Pages.

The website uses relative URLs and works both at a repository Pages address and at a dedicated user site (`username.github.io`). It requires no server, database or build workflow. The original institutional website and other academic sources are credited on the Sources & credits page.
