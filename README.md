# Clannos — San Francisco for Blender 4.5+ (4.5 LTS Certified)

**Big Tech mapped the world and hid the edit button. Not anymore.**

Real, surveyed 1:1 metre San Francisco (`2023 USGS 3DEP` Clean Base — **watertight building solids on measured terrain**) for **Blender 4.5 LTS**, with zero API tolls, zero GIS seat fees, and zero login.

- **Interactive Browser Viewer & Direct Downloads:** [https://clannos.com/sf/](https://clannos.com/sf/)
- **Clean Base Dataset Mirror (`128.45 MB`, Hugging Face):** [https://huggingface.co/datasets/clannos/san-francisco-clean-base](https://huggingface.co/datasets/clannos/san-francisco-clean-base)
- **Quick 1-Click Block Sample (`0.41 MB`, `39` inferred buildings):** [clannos-market-street-block.glb](https://clannos.com/downloads/block/clannos-market-street-block.glb)
- **Ready-to-Open Blender Starters & 1:2500 Print STL:** [clannos.com/sf/](https://clannos.com/sf/) (`clannos-market-street-starter.blend`, `clannos-market-street-render.blend`, `clannos-market-street-1-2500-stl.zip`)

> **Why aren't the `.glb` / `.zip` binaries inside this Git repo?** Git is great for code, manifests, SHA-256 proofs, and issues — terrible for `128.45 MB` binary meshes. All Clean Base `.glb` and `.zip` packs are hosted directly on [clannos.com/sf/](https://clannos.com/sf/) and mirrored on [Hugging Face](https://huggingface.co/datasets/clannos/san-francisco-clean-base). Optional Municipal Extras (`clannos.com/sf/` only) are excluded here and on Hugging Face.

## What's Inside This Repo

| File | Purpose | Licence |
| --- | --- | --- |
| [`import_full_sf_clannos.py`](import_full_sf_clannos.py) | Deterministic Blender 4.5+ batch importer (verifies SHA-256 before loading; 4.5 LTS certified) | **`MIT OR GPL-3.0-or-later`** |
| [`LICENSE`](LICENSE) & `LICENSES/` | Multi-component summary + verbatim `MIT.txt`, `GPL-3.0-or-later.txt`, `CC-BY-4.0.txt` | — |
| [`FULL-SF-PACK-MANIFEST.json`](FULL-SF-PACK-MANIFEST.json) | Exact byte sizes & SHA-256 digests for all `19` regional ZIPs (`128,448,871` bytes / `128.45 MB`) | CC BY 4.0 (Clannos contributions) |
| [`FULL-SF-CITYWIDE-PROOF-STATS.json`](FULL-SF-CITYWIDE-PROOF-STATS.json) | Geometry & terrain seam audit (`99,517` watertight building solids, `0` floating, `0` non-manifold, `0.000 m` max gap across `1,040` tested `4 m` pairs) | CC BY 4.0 (Clannos contributions) |
| [`DISTRICTS.json`](DISTRICTS.json) | Index of all `556/579` exported SF districts (`453` full terrain, `103` partial, `23` outside survey) | CC BY 4.0 (Clannos contributions) |
| [`README.txt`](README.txt) | Step-by-step Blender 4.5+ import guide (also kept at [`BLENDER-IMPORT-GUIDE.txt`](BLENDER-IMPORT-GUIDE.txt) for compatibility) | CC BY 4.0 (Clannos contributions) |
| [`LICENSE-AND-CREDITS.txt`](LICENSE-AND-CREDITS.txt) | Regional Clean Base credits, USGS public domain notices & scope boundaries | — |
| [`MARKET-STREET-BLOCK-LICENSE-AND-CREDITS.txt`](MARKET-STREET-BLOCK-LICENSE-AND-CREDITS.txt) | Single-block (`cd1362f1140e`) credits & USGS SHA-256 evidence (published as `downloads/block/LICENSE-AND-CREDITS.txt` on web) | — |

## Quickstart (30 Seconds)

### Option A — Single Block (`0.41 MB`, Market Street at Third)
1. Download [`clannos-market-street-block.glb`](https://clannos.com/downloads/block/clannos-market-street-block.glb) (`408,372` bytes · SHA-256 `a998e557e62f136fc8353efbe46326fc2b72091e379394bc5c6661ed757c0e07`) and keep [`MARKET-STREET-BLOCK-LICENSE-AND-CREDITS.txt`](MARKET-STREET-BLOCK-LICENSE-AND-CREDITS.txt).
2. Open **Blender 4.5 LTS** → **File → Import → glTF 2.0 (.glb/.gltf)** at default scale (`1` unit = `1` metre) → press `Home`.

### Option B — Full San Francisco (`556` Districts · `19` Regional ZIPs · `128.45 MB`)
1. Download one or all `19` Clean Base regional ZIPs from [clannos.com/sf/](https://clannos.com/sf/) or [Hugging Face](https://huggingface.co/datasets/clannos/san-francisco-clean-base) (`SF-2023-NE-E+00-N+00.zip` is `4,082,986` bytes · SHA-256 `c5f4d88c739eae2a2c8426beab480749c760b34d6fb57162248f0bba443dff05`).
2. Extract selected ZIPs into one folder (merging `districts/` without renaming `.glb` files).
3. Run `import_full_sf_clannos.py` inside Blender 4.5 LTS (see [`README.txt`](README.txt)).

## Verified Release Digests (V6.17 · Text Conversion Disabled via `.gitattributes`)

- `clannos-market-street-block.glb`: `408372` bytes · `a998e557e62f136fc8353efbe46326fc2b72091e379394bc5c6661ed757c0e07`
- `FULL-SF-PACK-MANIFEST.json`: `17059` bytes · `9c3f3f73c6c812edbf17db7d4d3455b0516867ec427546dfee4e4dbd63c3ddda`
- `FULL-SF-CITYWIDE-PROOF-STATS.json`: `7373` bytes · `957ff5de9e29374fbbf48289186545d9c4f6ac9858d19b084701c7251bb2fc89`
- `import_full_sf_clannos.py`: `16172` bytes · `1952745c6b7ba5fb2309180a75d55ec6aaa4bd4a7b919f5dae202b8972eef54d`
- `README.txt`: `4924` bytes · `bd5d0b6ec70a3b3a209c0874c032f63f6f315c30f0b1bcc7f799ded04daf274b`
- `DISTRICTS.json`: `293246` bytes · `40b38546d9e840de3ce83c7e6b5455d95f5b5180cdf626a683901d209b95b76f`
- `LICENSE`: `1537` bytes · `aa035eb3b69440e37627237bb41ae3843935e24a776c69981eeb1692be23f7e7`
- `LICENSE-AND-CREDITS.txt`: `2396` bytes · `7238c7921f2f3ee685b6eec62ddf1a2827cacc9a0a362b4df88d8993604ccb8a`
- `packs/SF-2023-NE-E+00-N+00.zip` (ZIP 01 NE): `4082986` bytes · `c5f4d88c739eae2a2c8426beab480749c760b34d6fb57162248f0bba443dff05`

### Verify in PowerShell (Regional Folder with `./packs/*.zip`)

```powershell
$ErrorActionPreference = 'Stop'
$manifest = 'FULL-SF-PACK-MANIFEST.json'
$expected = '9c3f3f73c6c812edbf17db7d4d3455b0516867ec427546dfee4e4dbd63c3ddda'
if ((Get-FileHash -LiteralPath $manifest -Algorithm SHA256).Hash -ne $expected) { throw 'Manifest mismatch' }
$release = Get-Content -LiteralPath $manifest -Raw -Encoding utf8 | ConvertFrom-Json
foreach ($pack in $release.packs) {
    $file = Get-Item -LiteralPath $pack.path
    if ($file.Length -ne $pack.bytes -or (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash -ne $pack.sha256) {
        throw "Pack mismatch $($file.Name)"
    }
}
```

## Licensing Clarity

- **Private compiler. Open 3D cities (`CC BY 4.0` on Clannos contributions).**
- **3D Clean Base geometry & docs:** [CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers Clannos contributions only. Underlying `2023 USGS 3DEP` data (`CA_SanFrancisco_1_B23`, Work Unit `300449`) remain in the U.S. public domain. Optional Municipal Extras (`clannos.com/sf/` only) are excluded here.
- **Blender helper (`import_full_sf_clannos.py`):** Dual-licensed **`MIT OR GPL-3.0-or-later`** — full texts in [`LICENSES/MIT.txt`](LICENSES/MIT.txt) and [`LICENSES/GPL-3.0-or-later.txt`](LICENSES/GPL-3.0-or-later.txt).
- **Proprietary software:** The Clannos compiler, ontology, web app, AI models, and `CLANNOS™` brand marks remain All Rights Reserved (`© 2026 CLANNOS LTD, SC881592`).

## Request the Next City or Export Format

Want **London**, **Tokyo**, **New York**, or **MuJoCo MJCF / URDF / OpenUSD / 3D GeoJSON + CRS** exports next? [Open an issue](https://github.com/clannos/san-francisco-blender/issues/new?template=request-city-or-format.md)!
