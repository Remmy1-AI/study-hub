# Docket: Google Play graphics (`study.mryeboah.docket`)

| File | Size | Notes |
|------|------|-------|
| `icon-512.png` | 512x512, 32-bit PNG (opaque) | Same "D" mark as the launcher icon in `docket-app/assets/images` |
| `feature-graphic-1024x500.png` | 1024x500, 24-bit PNG, no alpha | Docket title + tagline from the listing draft, portrait of Mr. Yeboah |
| `phone-screenshots/*.png` | 1080x1920 (9:16), 24-bit PNG, no alpha | Marketing style: maroon background, headline, real app screen in a Pixel-style Android frame |

## Screenshots

Raw captures are in `source/app-captures` (production web export of `docket-app`, same React Native
code as Android; headless Chrome, Android user agent, 360x760 @3x, signed out, live Supabase config).
`build_screenshots.py` adds a Pixel-style status bar (time, wifi, signal, battery, punch-hole),
gesture bar, device frame, maroon background and a short headline. The live catalogue has 17
programmes and **no courses or materials**, so Home and Downloads are empty states and are not included.
Libraries is scrolled to the end of the list so no tile is hidden behind the floating tab bar.
Re-capture once real materials are uploaded.

## Regenerate icon and feature graphic

```bash
pip install pillow
python3 store-assets/play/build_graphics.py            # store icon + feature graphic
python3 store-assets/play/build_graphics.py --launcher # also rewrites docket-app launcher/splash icons
python3 store-assets/play/build_screenshots.py         # phone screenshots from source/app-captures
```

Fonts in `source/` (Libre Baskerville Bold, DM Sans Medium) are SIL OFL, the same faces the app uses.
