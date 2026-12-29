# Toy Maker 1950

A 3D toy shop game. Make toys in the back, sell them in the front, and find out what the town falls in love with.

![Inside the toy shop](icons/screenshot.jpg)

## Play

**https://zakcraft.github.io/toymaker/**

## Put it on a tablet

- **iPad:** open the link in Safari, tap **Share**, then **Add to Home Screen**.
- **Android tablet:** open the link in Chrome and tap **Put it on this tablet**.

Wait until the first screen says the game is saved on your device. After that, it plays without the internet. Each place you play keeps its own shop.

## Controls

- **Tablet:** left thumb to walk, drag to look around, tap the buttons to do things.
- **Computer:** WASD to walk, mouse to look, E, F and R to do things, N for the notebook, M for sound, H for help.

## Turning on the link

In this repository: **Settings → Pages → Deploy from a branch → main → / (root) → Save**.

## Changing the game

There is nothing to build. `index.html` loads the files in `js/` in order. After changing any file, run `python3 tools/update-sw.py` so tablets that already have the game get the new version.

Saves are kept in the browser under the name `toymaker1950`.

## Thanks

[three.js](https://threejs.org) (MIT) and the fonts Jost, Yellowtail, Chango and Shrikhand. Their licenses are in `licenses/`. Made with Claude.
