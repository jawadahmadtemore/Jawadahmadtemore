# GitHub Pages Deployment

The portfolio website lives in the `docs/` folder so this repository can serve both purposes:

- `README.md` — GitHub profile README
- `docs/index.html` — portfolio website published with GitHub Pages

## Publish

1. Push this repository to GitHub.
2. Open the repository on GitHub.
3. Go to **Settings → Pages**.
4. Under **Build and deployment**, choose **Deploy from a branch**.
5. Select branch **main** and folder **/docs**.
6. Click **Save**.
7. Wait for GitHub to publish, then open:
   https://jawadahmadtemore.github.io/Jawadahmadtemore/

GitHub Pages was enabled for this repository on 2026-12-14 (main branch, /docs folder) and the site is live at https://jawadahmadtemore.github.io/Jawadahmadtemore/. There is intentionally no root `index.html`: `docs/index.html` is the single website entry point, avoiding duplicated pages.

## Custom domain later

1. Buy a domain from a registrar.
2. In **Settings → Pages → Custom domain**, enter the domain and save.
3. At the registrar, add the DNS records GitHub shows for that domain.
4. Wait for DNS verification, then enable **Enforce HTTPS** when GitHub makes it available.
5. Update the canonical and Open Graph URLs in `docs/index.html` to the custom domain.

Do not add a `CNAME` file until the real domain is ready and verified.

## Multilingual site (v5)

- Six static language versions live under `docs/en/`, `docs/ps/`, `docs/ar/`, `docs/de/`, `docs/fr/` and `docs/fa/`, each with `index.html` and `resume.html`.
- `docs/index.html` detects the saved/browser language and redirects; English is the fallback.
- To regenerate after editing translations: `python3 tools/build_multilingual.py`
- Pashto, Arabic and Persian pages use `dir="rtl"`; English, German and French use `dir="ltr"`.
