# sahil016.github.io

Personal portfolio for Sahil Diwan — plain HTML and CSS. No build step, no
dependencies, no JavaScript, no tracking.

## Files

| File | Purpose |
|---|---|
| `index.html` | All content. Edit text here. |
| `style.css` | All styling. Colours are CSS variables at the top. |
| `README.md` | This file (not served on the live site). |

## Publish to GitHub Pages

1. Create a **public** repo named exactly `sahil016.github.io`.
2. Upload `index.html` and `style.css` to the repo root (not a subfolder).
3. Repo → **Settings** → **Pages**.
4. Under *Build and deployment*: Source = **Deploy from a branch**,
   Branch = **main**, Folder = **/ (root)** → **Save**.
5. Wait ~1 minute. Live at <https://sahil016.github.io>.

> The repo name must match your username exactly for the site to live at the
> root URL. Any other name gives you `sahil016.github.io/repo-name/` instead.

## Editing

- **Colours**: the `:root` block at the top of `style.css`.
- **Placeholders**: search `index.html` for `EDIT` — those are the spots
  waiting on a LinkedIn URL or a public repo link.
- **Adding a project**: copy one `<article class="project">` block and edit.

## Note on the DevBlog link

The DevBlog demo runs on Render's free tier, which sleeps when idle. The first
visit after a quiet period can take ~60 seconds to load. That's expected.