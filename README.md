# Balloon 🎈

A tiny crayon-style game: hold on to your balloons and float up past branches, birds, thunderclouds and meteors, all the way to the moon.

- **Play:** open `index.html`, or the GitHub Pages link once Pages is on
- **Controls:** drag left/right anywhere on the screen; on a computer use the arrow keys, P to pause
- **Score:** height plus daring points. Brush past an obstacle without touching it for +5, and keep chaining close shaves for combos (x2, x3…). Reaching the moon gives +300.
- **Ghost:** your best run flies along with you as a see-through ghost.
- **Set pieces:** besides random rows, hand-designed segments (branch zigzags, narrow gates, bird V-flocks, alternating thunderclouds, meteor showers, quiet breathers) mix in by height.
- **Sound:** a slow music-box loop, wind that follows your speed, bird chirps, thunder and a bell for close shaves. It mixes with other audio instead of stopping it. Android phones also get a light buzz.
- **Second chance:** one free REVIVE per run; tap during the fall to skip straight to the card.
- **Offline:** once opened online, the game keeps a copy (`sw.js`), so it also works from the home screen without a connection.
- **Test mode:** add `?test` (or `#test`) to the address: you can't crash, tapping the height bar jumps to that height, and nothing is saved.
- **Daily:** the same course for everyone each day, so you can compare scores and share them.
- **Art and letters:** everything is hand-drawn crayon; letters are `src/sprites/g_*.png`
- **Change the art:** replace the images in `src/sprites/`, then run `python3 src/build.py` to rebuild `index.html`
