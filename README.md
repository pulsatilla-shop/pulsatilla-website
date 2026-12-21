# Pulsatilla, a portfolio site by Paula Dreger

A static website (plain HTML, CSS and a little JavaScript). No framework, no database.
The finished site is in `docs/`. Everything in it is generated from `content.py` and `static/`.

## Folder map

| Path | What it is |
|---|---|
| `content.py` | **All text and settings**: email, Instagram, newsletter link, projects, writing, library, about, information. Edit here. |
| `build.py` | Page templates. Run it to rebuild `docs/`. |
| `static/style.css` | All styling (colours are variables at the top). |
| `static/site.js` | Menu, clock, image viewer, journal page-turn, newsletter form. |
| `assets/` | All images, your handwritten logo (`logo-pulsatilla.png`) and your flower (`flower.png`). |
| `docs/` | The built site. This is what you publish. |
| `make_readymag.py` + `readymag/` | Readymag kit, see `readymag/README.md`. |

## Edit and rebuild

```bash
pip install pillow
python3 build.py        # rebuilds docs/
```

Open `docs/index.html` in a browser to check. You can also edit `docs/*.html` by hand, but the next
`build.py` run will overwrite those changes, so prefer `content.py`.

Common edits (all in `content.py`):
- `EMAIL`, `INSTAGRAM`: replace the placeholders.
- `NEWSLETTER_ACTION`: paste the form URL of your newsletter service (Mailchimp, Buttondown, Substack ...). While it is empty, the form politely says sign-up is not open yet.
- `WRITING`: one entry per piece (date, title, one-line teaser, paragraphs). The journal builds its table of contents from this list.
- `PROJECTS`, `GALLERY`, `SKETCHES`, `LIBRARY`, `ABOUT_PARAS`, `INFO_PARAS`: text and image lists.
- To add an image: drop it into `assets/`, then add its file name to a list.

Where the journal artwork comes from: `assets/wc-left.jpg`, `toc-right.jpg`, `blank-right.jpg`, `paper-left.jpg`, `coil.svg`.
Swap those files to change the look of the book; keep the same names and proportions (1100 x 1449 px pages).

## Publish on GitHub Pages

1. Create a repository on GitHub and upload this whole folder (or `git init`, `git add .`, `git commit`, `git push`).
2. Repository **Settings > Pages > Build and deployment**: Source "Deploy from a branch", branch `main`, folder `/docs`.
3. After a minute the site is live at `https://YOUR-USERNAME.github.io/YOUR-REPO/`. A custom domain can be added on the same page.

## Notes

- The shop (`https://pulsatilla.shop`) is only linked from the bag icon on the brand pages.
- Personal pages (Information, Archive, Sketches, Writing) have no Pulsatilla logo, so they can move to their own domain later: copy those pages and the files they use.
- Fonts (Fraunces, Karla, EB Garamond, Pinyon Script) load from Google Fonts. Your logo is an image, never a font.
- Some photos are small because they were taken from the PDF portfolio. Replace them with originals under the same file name.
