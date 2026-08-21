# Bharat Nexus — Frontend (Phase 1: Visual/UX only)

Premium, map-first frontend for **Bharat Nexus — Spatial Decision Intelligence**.
This phase is intentionally **frontend-only**: no real or fake geographic data,
no backend, no GIS datasets. It exists to communicate product direction with a
polished, trustworthy visual experience.

## Run it

```bash
npm install
npm run dev       # local dev server
npm run build     # production build → dist/
npm run preview   # preview the production build
```

## What's here

- **Cinematic intro** (`src/components/IntroExperience.tsx`) — fullscreen video
  → logo moment → fade into the workspace. Skippable, keyboard/reduced-motion safe.
- **Header** (`src/components/Header.tsx`) — floating brand lockup, search entry,
  layers toggle, workspace settings. No marketing nav.
- **Search** (`src/components/SearchOverlay.tsx`) — Cmd/Ctrl+K command-style
  search with an honest empty state ("Spatial data will appear here when
  connected."). No fabricated results.
- **Map workspace** (`src/components/MapWorkspace.tsx`) — the signature ambient
  "breathing contour" canvas, an honest empty state, and a quiet reveal of the
  Search → Explore → Analyse → Decide flow (no permanent decision dashboard).
- **Layers panel** (`src/components/LayersPanel.tsx`) — the six future dataset
  categories, all marked "Coming soon."
- **Data contract** (`src/types/spatial.ts`) — the `SpatialDataset` interface
  future phases will populate. Nothing in it is loaded with real data.

## Brand assets

`public/assets/brand/` — the official logo, used as-is:
- `bharat-nexus-logo.png` — original supplied artwork (unmodified)
- `bn-emblem.png` — the circular mark alone, background keyed to transparent
  (flood-filled from the canvas edge, so internal white details like the
  network dots and the "B" counter are preserved) — used in the header and the
  intro's logo moment
- `bn-lockup.png` — emblem + wordmark, same transparent treatment — available
  for larger placements

`public/assets/videos/bharat-nexus-intro.mp4` — the official intro video, played
back as-is (no re-cut, no CSS reproduction).

## Next phase

Real spatial datasets, the map engine, and the decision/analysis layer are out
of scope here by design — see the build brief this was built from for the full
list of what's intentionally deferred.
