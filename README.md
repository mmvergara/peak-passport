<div align="center">

<img src="./public/logo.svg" width="120" alt="PEAK Passport Maker logo" />

# PEAK Passport Maker

**Make your own scout passport from the co-op climbing game PEAK.**<br />
Add your scout pic, name, ascent sash and biome stamps, then download a PNG or share it to your Instagram story.

[![Live site](https://img.shields.io/badge/try_it-peak--passport.pages.dev-5b93dc?logo=cloudflarepages&logoColor=white)](https://peak-passport.pages.dev)
[![Deploy](https://github.com/mmvergara/peak-passport/actions/workflows/deploy.yml/badge.svg)](https://github.com/mmvergara/peak-passport/actions/workflows/deploy.yml)

<a href="https://peak-passport.pages.dev"><img src="./showcase2.png" width="840" alt="PEAK Passport Maker showing a scout passport with a photo, name, passport number, Ascent 8 Scoutmaster sash and twelve biome stamps, next to the photo, identity and ascent controls" /></a>

[Make yours](https://peak-passport.pages.dev) · [Features](#features) · [How to use](#how-to-use) · [Ascents and stamps](#ascents-and-stamps)

</div>

---

## Why

You've cleared ascents and climbed through biomes in PEAK, but there's nothing to show for it outside the game. **PEAK Passport Maker** turns that progress into a passport: your character's photo, your name, the highest ascent you've cleared and every biome you've climbed through, stamped like a real travel document.

It's a free, fan-made web app. Open the page, fill it in, and save a PNG. No account, no install, and your photo never leaves your browser.

## Features

- **Scout photo**: upload, drag and drop, or paste a screenshot. Drag to move it and scroll to zoom.
- **Identity page**: name, passport number (its letter follows your name, like in-game), nationality (CRABLAND by default) and date of issue.
- **Ascent sash**: pick any ascent from Peak (Tadpole) to Ascent 8 (Scoutmaster). The medal takes that sash's color.
- **Expedition stamps**: stamp every biome you've reached. Locked ones show "?".
- **Download as PNG** in one click.
- **Share to your story**: three 9:16 layouts (Paper, Summit, Ascent) sized for Instagram Stories, shared straight from your phone.
- **Remembers your passport**: your details are kept in your browser between visits.
- **Private**: everything is drawn on an HTML canvas in your browser. Nothing is uploaded.

## How to use

1. Open **[peak-passport.pages.dev](https://peak-passport.pages.dev)**.
2. Take a screenshot of your scout in-game, then drop, paste or upload it.
3. Fill in your name, passport number, nationality and date of issue.
4. Pick your highest ascent and stamp the biomes you've reached.
5. Click **Download** for a PNG, or **Share as Story** to pick a layout for Instagram.

## Ascents and stamps

<table>
  <tr>
    <th align="left">Ascent sashes</th>
    <th align="left">Expedition stamps</th>
  </tr>
  <tr valign="top">
    <td>

| Ascent | Sash        |
| ------ | ----------- |
| Peak   | Tadpole     |
| 1      | Rabbit      |
| 2      | Raccoon     |
| 3      | Mule        |
| 4      | Kangaroo    |
| 5      | Owl         |
| 6      | Wolf        |
| 7      | Goat        |
| 8      | Scoutmaster |

</td>
    <td>

Shore, Tropics, Roots, Alpine, Mesa, Caldera, Gloom, The Kiln, The Citadel and Peak.

Plus two secret stamps: **Tomb** and **Nadir** 👀

</td>
  </tr>
</table>

## Run it locally

No build step. Clone the repo and open `public/index.html` in your browser.

```sh
git clone https://github.com/mmvergara/peak-passport.git
open peak-passport/public/index.html   # or xdg-open on Linux
```

## Contributing

Issues and pull requests are welcome, whether it's a bug, a new stamp, or a new story layout. Keep it dependency-free: plain HTML, CSS and JavaScript.

## Credits

Made with ♥ by [@itscrownie](https://x.com/itscrownie).

Unofficial fan project. Not affiliated with Aggro Crab or Landfall. PEAK and its art belong to them.

<p align="center">see you at the summit 🏁</p>
