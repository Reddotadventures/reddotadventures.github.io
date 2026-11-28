# Franklin's Red Dot Adventures — website

Website for **Franklin's Red Dot Adventures™** by Rich Hildreth.

- **Live:** https://franklinsreddotadventures.com (GitHub Pages, from the `reddotadventures.github.io` repo)
- **Origin:** a static React (Vite) build first deployed at https://lambent-liger-2c58b8.netlify.app/

## Layout

```
web/                     The site exactly as served (index.html, assets/, favicon.svg, CNAME)
scripts/mirror_netlify.py  Re-pulls web/ from the Netlify deploy
.github/workflows/pages.yml  Publishes web/ to GitHub Pages on every push to main
```

## Preview locally

```bash
python -m http.server 8080 --directory web
```

Then open http://localhost:8080.

## Deploying

Push to `main`. The workflow uploads `web/` and GitHub Pages serves it at the custom domain in
`web/CNAME`. In the repo settings, Pages → Source must be set to **GitHub Actions**.

## Notes

- Only the compiled build is here, not the React source. Small text fixes can be made in the
  minified `web/assets/index-*.js`. Anything bigger needs the original Vite project.
- The contact form opens the visitor's email app (`mailto:`), so it doesn't need a backend.
- The page still links to the retired Wix site (`https://www.richhildreth.com/` and
  `/about`, in the "Official website" social card) and uses the `Rich@Richhildreth.com` email.
- The Wix-era backup is kept locally outside this repo, in `C:\code\franklin-wix-backup`.
