# Aditya Prabhu — Portfolio

A responsive, bilingual static portfolio for a final-year Robotics and AI student. The public site is hosted at https://aditya-prabhu-portfolio.netlify.app/.

## Run or deploy

Open `index.html`, or run `python -m http.server 8000` and visit `http://localhost:8000`. Deploy the directory containing `index.html` to Netlify; no server or build command is needed for the generated site.

## Maintain content

- `content/portfolio.json`: English and Kannada section content, project case studies and public site URL. Update both languages when editing facts.
- `content/layout.html`: shared page template, navigation and modal markup.
- `tools/build.py`: generates `index.html`, the public URL script and QR image. Install dependencies with `pip install -r requirements.txt`, then run `python tools/build.py` after changes.
- `tools/admin.py`: existing local content editing utility (not needed for hosting).
- `styles.css`, `enhancements.css`: base responsive styles and design/theme refinements.
- `script.js`, `language.js`, `gallery.js`, `theme.js`, `enhancements.js`: navigation, form submission, modals, bilingual switching, galleries, theme and sharing.
- `images/`: original and optimized WebP assets.

## Featured work

Siriva and Siriva Market are separate product case studies based on the V13 source, with Savyanta Solutions presented in a dedicated entrepreneurial initiative section. Both language versions are maintained in content/portfolio.json. Udupi Mallige is ongoing computer vision research using Grounding DINO and SAM 2.1; diagnostic accuracy is not yet validated. Other projects include Schoint Finder, Telegram AI Bot, Recipe Generator and this portfolio.

## Verification and limitations

JavaScript syntax, local image references and duplicate IDs within each language were checked. Browser navigation was blocked in the editing environment, so interactive and visual browser checks remain necessary. External services (Formspree, Google Drive résumé, hosted projects and Font Awesome) were retained but not live-tested. Verify the current résumé, personal details, certificate privacy and external links before publishing. No Git history is included in the distribution.

### Recruiter overview and combined Siriva case study
Siriva is one project, with Siriva Market documented as an integrated marketplace module. The recruiter overview uses five manually navigable cards, with arrow controls, pagination, keyboard navigation and touch gestures. Both themes use shared CSS tokens. Rebuild after editing `content/portfolio.json` using `python tools/build.py`.

### Kannada typography and translation feedback
Kannada uses Tiro Kannada for display headings and Noto Sans Kannada for compact, readable body text. Fonts load from Google Fonts only in Kannada mode, with system fallbacks. Kannada-only overrides are in `enhancements.css`. The translation feedback notice lives in `content/layout.html` and links to the existing contact section. Run `python tools/build.py` after changing the template.
