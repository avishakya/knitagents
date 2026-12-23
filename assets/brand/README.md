# KnitAgents brand assets

Use the [brand guidelines](../../docs/brand-guidelines.md) for positioning, voice,
logo placement, color, and typography. These files use only the two supplied
wool-ball variants.

## Files

| Path | Contents |
| --- | --- |
| `masters/knitagents-logo-textured.png` | Image #1, unchanged 1024 × 1024 transparent PNG |
| `masters/knitagents-logo-simplified.png` | Image #2, unchanged 1024 × 1024 transparent PNG |
| `png/knitagents-logo-textured-{size}.png` | Transparent square exports: 64, 128, 180, 192, 256, 400, 512, 1024px |
| `png/knitagents-logo-simplified-{size}.png` | Transparent square exports: 16, 32, 48, 64, 128, 180, 192, 256, 400, 512, 1024px |
| `icons/favicon.ico` | Simplified mark with 16, 32, and 48px frames |
| `icons/apple-touch-icon-light-180.png` | Textured mark on white; 180 × 180px |
| `icons/apple-touch-icon-dark-180.png` | Textured mark on Deep Slate; 180 × 180px |
| `social/knitagents-logo-canvas-light-1280x640.png` | Centered 256px textured-logo tile on white; no text |
| `social/knitagents-logo-canvas-dark-1280x640.png` | Centered 256px textured-logo tile on Deep Slate; no text |
| `manifest.json` | Machine-readable inventory, dimensions, purposes, and checksums |

Choose the variant using its displayed size: simplified below 64 CSS pixels,
textured at 64px and above, with simplified also suitable for larger compact UI.
Tiny favicon bands may merge; inspect them in the intended browser before release.
Check the dark icon on the target surface because its indigo bands have low
contrast against Deep Slate. The light icon gives those bands more separation.

The square PNG exports preserve the full original canvas and alpha, resample
with Lanczos, and add a 5% canvas inset per side for clear space. Their visible
artwork is smaller than their canvas. The touch icons instead inset the source
canvas by 20px. No exports upscale the original source. The 1024px padded
exports differ from the unchanged 1024px masters by this inset.

The originals have faint residual alpha pixels outside the visible yarn. These
are retained; no background extraction, recoloring, redrawing, or cropping was
performed. Both originals are raster images. SVG/vector, monochrome, finished
wordmark lockups, maskable app icons, and finished social copy are not bundled.
The social canvases provide the requested dimensions for future compositions.

## Regenerate

Only this optional artwork utility requires Pillow. Pack generation retains its
existing standard-library-only dependency contract. From the repository root,
with Pillow available in your chosen Python environment:

```sh
python3 scripts/export_brand_assets.py
```

If needed, install Pillow into a separate tooling environment:

```sh
python3 -m venv /tmp/knitagents-brand-tools
/tmp/knitagents-brand-tools/bin/python -m pip install Pillow
/tmp/knitagents-brand-tools/bin/python scripts/export_brand_assets.py
```

Use a Pillow version available for your Python environment. The manifest records the
resulting file checksums, not a promise of identical bytes across Pillow versions.
The script writes derivatives and the manifest, leaving masters unchanged.
To add a square size, edit `SIZES` in the script and regenerate. Keep published
filenames stable when the identity has not changed.
