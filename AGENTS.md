# Sobi Packaging static demo

Use [docs/project-map.md](docs/project-map.md) to locate static routes, assets, data, and the exporter.

Read README.md, docs/production-boundary.md and docs/harness/09-production-go-live.md before edits. This repository is static HTML/CSS/JS, published by GitHub Pages from main. The live WordPress website baobigiaysobi.vn has a separate hosting database and deployment process documented in the WordPress repository go-live-process-details/ folder.

- Preserve reviewed styling, responsive behavior, catalogue filters, gallery and editorial tables/TOC.
- Confirm the source environment and export scope; live CMS changes do not automatically synchronize here.
- Never import credentials, SQL dumps, private quote files, SSL keys, PHP runtime, licensed parent theme or production tracking configuration into this static repository.
- Keep documentation updates distinct from UI changes and record what was actually verified. Do not claim demo output is the current live database or current Google index.
