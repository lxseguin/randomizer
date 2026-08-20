# 🎲 Randomizer

A free, fun, colorful random number generator. Pick a min and max, hit **Generate**, and get a number with a confetti burst. No ads, no cost, works offline once added to your home screen.

**Live app:** https://lxseguin.github.io/randomizer/

## Features
- Min / max range with inclusive results
- Big animated number + confetti 🎉
- Reset button
- Remembers your last range
- Works offline and installs to your phone's home screen like a real app

## 📱 Add it to your phone's home screen

### iPhone / iPad (Safari)
1. Open the link in **Safari**: https://lxseguin.github.io/randomizer/
2. Tap the **Share** button (the square with an up arrow).
3. Scroll down and tap **Add to Home Screen**.
4. Tap **Add**. The 🎲 icon appears on your home screen — open it and it runs full-screen like an app.

### Android (Chrome)
1. Open the link in **Chrome**: https://lxseguin.github.io/randomizer/
2. Tap the **⋮** menu (top right).
3. Tap **Add to Home screen** (or **Install app**).
4. Tap **Add / Install**.

## Local development
Just open `index.html` in a browser, or serve the folder:
```
python3 -m http.server 8000
```
Then visit http://localhost:8000

To regenerate the icons: `python3 make_icons.py` (needs Pillow: `pip install pillow`).
