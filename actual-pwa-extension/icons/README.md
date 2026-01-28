# Extension Icons

This directory should contain icon files for the browser extension.

## Required Icons

The manifest.json references these icon sizes:
- `icon-16.png` - 16x16 pixels (toolbar icon)
- `icon-48.png` - 48x48 pixels (extension management)
- `icon-128.png` - 128x128 pixels (Chrome Web Store)

## Creating Icons

You can create these icons using any image editor. The icons should:
- Use a simple, recognizable design (e.g., a receipt with a camera)
- Have transparent backgrounds (PNG format)
- Use colors that work well on light and dark backgrounds

### Quick Icon Generation

If you need placeholder icons quickly:

```bash
# Create simple colored squares as placeholders
convert -size 16x16 xc:#0066cc icon-16.png
convert -size 48x48 xc:#0066cc icon-48.png
convert -size 128x128 xc:#0066cc icon-128.png
```

Or use an online icon generator:
- https://favicon.io/
- https://www.figma.com/
- https://www.canva.com/

## Icon Design Ideas

Suggested elements:
- 📷 Camera symbol (for receipt capture)
- 🧾 Receipt/paper symbol
- 💰 Dollar sign or coin
- Combination of the above

Keep it simple and professional!
