# Colin Chow Portfolio — Site Conventions

Plain static HTML site (no build step, no framework). Each page is a
self-contained `.html` file with its own `<style>` and `<script>`.

## Folder layout

- `index.html` — homepage (must stay at the root for Vercel)
- `pages/` — section pages (`films`, `marketing`, `photos`, `credits`,
  `sketchbook`, `zetamac`)
- `pages/projects/` — individual project pages
- `assets/` — all media (images, videos, logos, `yuh.png`, `og-image.jpg`)

## Page structure patterns

- All asset and page paths are root-absolute (`/assets/...`, `/films`,
  `/projects/two-man`) so they resolve correctly no matter which pretty
  URL a page is served from. Don't use relative paths like `../`.
- Pretty URLs (`/home`, `/films`, `/marketing`, `/photos`, `/credits`,
  `/sketchbook`, `/zetamac`, `/projects/<slug>`) are backed by rewrites
  in both `vercel.json` (production) and `dev-server.py` (local
  preview) — add both when introducing a new pretty URL. Old `.html`
  URLs redirect in `vercel.json`.
- Nav (`Work / About / Credits / Sketchbook`) and the mobile menu are
  duplicated per-page (no shared partial/include). Keep them in sync
  when adding a nav item.
