# Store Tamers

Marketing site for Store Tamers: Shopify and Shopify Plus build, fix, care and growth services.

Plain static HTML, CSS and JavaScript, served by GitHub Pages from the `main` branch root.

## Pages

| File | Page |
| --- | --- |
| `index.html` | Home |
| `build.html` | Build: new stores and migrations |
| `fix.html` | Fix: one-off repairs |
| `care.html` | Care: monthly maintenance plans |
| `grow.html` | Grow: CRO and speed |
| `work.html` | Selected work |
| `privacy.html`, `terms.html` | Legal |

Shared styles live in `css/site.css`; the hero demo cards and the contact form live in `js/site.js`.

## Contact form

GitHub Pages has no server, so the form opens the visitor's email app with the message filled in.
Set the address in `js/site.js` (`CONTACT_EMAIL`). To receive submissions directly instead, point the
form at a form service such as Formspree or Basin.

## Local preview

```sh
python3 -m http.server 8000
```

Then open http://localhost:8000.
