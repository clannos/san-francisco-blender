# Clannos — San Francisco for Blender 4.5 LTS

**Big Tech mapped the world and hid the edit button. Not anymore.**

Real, surveyed 1:1 metre San Francisco (`2023 USGS 3DEP` Clean Base — **watertight building solids on measured terrain**) for **Blender 4.5 LTS**, with zero API tolls, zero GIS seat fees, and zero login.

- **Interactive Browser Viewer & Direct Downloads:** [https://clannos.com/sf/](https://clannos.com/sf/)
- **Clean Base Dataset Mirror (`128.45 MB`, Hugging Face):** [https://huggingface.co/datasets/clannos/san-francisco-clean-base](https://huggingface.co/datasets/clannos/san-francisco-clean-base)
- **Quick 1-Click Block Sample (`0.41 MB`, `39` inferred buildings):** [clannos-market-street-block.glb](https://clannos.com/downloads/block/clannos-market-street-block.glb)

> **Why aren't the `.glb` / `.zip` binaries inside this Git repo?** Git is great for code, manifests, SHA-256 proofs, and issues — terrible for `128.45 MB` binary meshes. All Clean Base `.glb` and `.zip` packs are hosted directly on [clannos.com/sf/](https://clannos.com/sf/) and mirrored on [Hugging Face](https://huggingface.co/datasets/clannos/san-francisco-clean-base). Optional Municipal Extras (`clannos.com/sf/` only) are excluded here and on Hugging Face.

## What's Inside This Repo

| File | Purpose | Licence |
| --- | --- | --- |
| [`import_full_sf_clannos.py`](import_full_sf_clannos.py) | Deterministic Blender 4.5 LTS batch importer (verifies SHA-256 before loading) | **`MIT OR GPL-3.0-or-later`** |
| [`LICENSE`](LICENSE) & `LICENSES/` | Multi-component summary + verbatim `MIT.txt`, `GPL-3.0-or-later.txt`, `CC-BY-4.0.txt` | — |
| [`FULL-SF-PACK-MANIFEST.json`](FULL-SF-PACK-MANIFEST.json) | Exact byte sizes & SHA-256 digests for all `19` regional ZIPs (`128.45 MB`) | CC BY 4.0 (Clannos contributions) |
| [`FULL-SF-CITYWIDE-PROOF-STATS.json`](FULL-SF-CITYWIDE-PROOF-STATS.json) | Geometry & terrain seam audit (`99,517` watertight building solids, `0` floating, `0` non-manifold, `0.000 m` max gap across `1,040` tested `4 m` pairs) | CC BY 4.0 (Clannos contributions) |
| [`DISTRICTS.json`](DISTRICTS.json) | Index of all `556/579` exported SF districts (`453` full terrain, `103` partial, `23` outside survey) | CC BY 4.0 (Clannos contributions) |
| [`BLENDER-IMPORT-GUIDE.txt`](BLENDER-IMPORT-GUIDE.txt) | Step-by-step Blender 4.5 LTS import guide (named `README.txt` inside ZIPs/HF) | CC BY 4.0 (Clannos contributions) |
| [`LICENSE-AND-CREDITS.txt`](LICENSE-AND-CREDITS.txt) | Regional Clean Base credits, USGS public domain notices & scope boundaries | — |
| [`MARKET-STREET-BLOCK-LICENSE-AND-CREDITS.txt`](MARKET-STREET-BLOCK-LICENSE-AND-CREDITS.txt) | Single-block (`cd1362f1140e`) credits & USGS SHA-256 evidence (published as `downloads/block/LICENSE-AND-CREDITS.txt` on web) | — |

## Quickstart (30 Seconds)

### Option A — Single Block (`0.41 MB`, Market Street at Third)
1. Download [`clannos-market-street-block.glb`](https://clannos.com/downloads/block/clannos-market-street-block.glb) (`408,372` bytes · SHA-256 `a998e557e62f136fc8353efbe46326fc2b72091e379394bc5c6661ed757c0e07`) and keep [`MARKET-STREET-BLOCK-LICENSE-AND-CREDITS.txt`](MARKET-STREET-BLOCK-LICENSE-AND-CREDITS.txt).
2. Open **Blender 4.5 LTS** → **File → Import → glTF 2.0 (.glb/.gltf)** at default scale (`1` unit = `1` metre) → press `Home`.

### Option B — Full San Francisco (`556` Districts · `19` Regional ZIPs · `128.45 MB`)
1. Download one or all `19` Clean Base regional ZIPs from [clannos.com/sf/](https://clannos.com/sf/) or [Hugging Face](https://huggingface.co/datasets/clannos/san-francisco-clean-base) (`SF-2023-NE-E+00-N+00.zip` is `4,082,785` bytes · SHA-256 `e0b7abb739028b4a0dae047450bd0dce33f3df9dd57fe65072045b3d177aa7e9`).
2. Extract selected ZIPs into one folder (merging `districts/` without renaming `.glb` files).
3. Run `import_full_sf_clannos.py` inside Blender 4.5 LTS (see [`BLENDER-IMPORT-GUIDE.txt`](BLENDER-IMPORT-GUIDE.txt)).

## Verified Release Digests (LF Line Endings Enforced via `.gitattributes`)

- `clannos-market-street-block.glb`: `408372` bytes · `a998e557e62f136fc8353efbe46326fc2b72091e379394bc5c6661ed757c0e07`
- `FULL-SF-PACK-MANIFEST.json`: `16766` bytes · `bce5f468e414e00f6831480b6ae66beeaa309acb446df76cba87462f30f021ac`
- `import_full_sf_clannos.py`: `15708` bytes · `63d60d2b80601e9796e74a3d8b7191c1b99a0c73a34597ff675d5c5745235233`
- `packs/SF-2023-NE-E+00-N+00.zip` (ZIP 01 NE): `4082785` bytes · `e0b7abb739028b4a0dae047450bd0dce33f3df9dd57fe65072045b3d177aa7e9`

## Licensing Clarity

- **Private compiler. Open 3D cities (`CC BY 4.0` on Clannos contributions).**
- **3D Clean Base geometry & docs:** [CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers Clannos contributions only. Underlying `2023 USGS 3DEP` data (`CA_SanFrancisco_1_B23`, Work Unit `300449`) remain in the U.S. public domain. Optional Municipal Extras (`clannos.com/sf/` only) are excluded here.
- **Blender helper (`import_full_sf_clannos.py`):** Dual-licensed **`MIT OR GPL-3.0-or-later`** — full texts in [`LICENSES/MIT.txt`](LICENSES/MIT.txt) and [`LICENSES/GPL-3.0-or-later.txt`](LICENSES/GPL-3.0-or-later.txt).
- **Proprietary software:** The Clannos compiler, ontology, web app, AI models, and `CLANNOS™` brand marks remain All Rights Reserved (`© 2026 CLANNOS LTD, SC881592`).

## Request the Next City or Export Format

Want **London**, **Tokyo**, **New York**, or **MuJoCo MJCF / URDF / OpenUSD / 3D GeoJSON + CRS** exports next? [Open an issue](https://github.com/clannos/san-francisco-blender/issues/new?template=request-city-or-format.md)!
