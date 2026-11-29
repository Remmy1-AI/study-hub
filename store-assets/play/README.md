# Docket: Google Play graphics (`study.mryeboah.docket`)

| File | Size | Notes |
|------|------|-------|
| `icon-512.png` | 512x512, 32-bit PNG (opaque) | Same "D" mark as the launcher icon in `docket-app/assets/images` |
| `feature-graphic-1024x500.png` | 1024x500, 24-bit PNG, no alpha | Docket title + tagline from the listing draft, portrait of Mr. Yeboah |
| `phone-screenshots/*.png` | 1080x1920 (9:16), 24-bit PNG | Real app screens against the live Supabase project |

## Screenshots

Captured from the production web export of `docket-app` (same React Native code as Android) in
headless Chrome (Android Pixel user agent, 360x640 @3x), signed out; full-screen captures with no device frame, mockup or added text. The live catalogue currently has 17 programmes and
**no courses or materials**, so Home and Downloads are mostly empty states and are not included.
Re-capture Home, a course and a resource once real materials are uploaded.

## Regenerate icon and feature graphic

```bash
pip install pillow
python3 store-assets/play/build_graphics.py            # store icon + feature graphic
python3 store-assets/play/build_graphics.py --launcher # also rewrites docket-app launcher/splash icons
```

Fonts in `source/` (Libre Baskerville Bold, DM Sans Medium) are SIL OFL, the same faces the app uses.
