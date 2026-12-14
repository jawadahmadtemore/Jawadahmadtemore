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

GitHub Pages is not live until these settings are saved and the deployment finishes.

## Custom domain later

1. Buy a domain from a registrar.
2. In **Settings → Pages → Custom domain**, enter the domain and save.
3. At the registrar, add the DNS records GitHub shows for that domain.
4. Wait for DNS verification, then enable **Enforce HTTPS** when GitHub makes it available.
5. Update the canonical and Open Graph URLs in `docs/index.html` to the custom domain.

Do not add a `CNAME` file until the real domain is ready and verified.
