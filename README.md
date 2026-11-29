<div align="center">

<img src="./public/logo.svg" width="120" alt="PEAK Passport Maker logo" />

# PEAK Passport Maker

**Make your own scout passport from the co-op climbing game PEAK.**<br />
Add your scout pic, name, ascent sash and biome stamps, then download a PNG or share it to your Instagram story.

[![Live site](https://img.shields.io/badge/try_it-peak--passport.pages.dev-5b93dc?logo=cloudflarepages&logoColor=white)](https://peak-passport.pages.dev)
[![Deploy](https://github.com/mmvergara/peak-passport/actions/workflows/deploy.yml/badge.svg)](https://github.com/mmvergara/peak-passport/actions/workflows/deploy.yml)
[![Stars](https://img.shields.io/github/stars/mmvergara/peak-passport?style=flat&color=5b93dc)](https://github.com/mmvergara/peak-passport/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/mmvergara/peak-passport?color=5b93dc)](https://github.com/mmvergara/peak-passport/commits/main)

![Vanilla JS](https://img.shields.io/badge/vanilla-JavaScript-F7DF1E?logo=javascript&logoColor=black)
![HTML Canvas](https://img.shields.io/badge/HTML-Canvas-E34F26?logo=html5&logoColor=white)
![No build step](https://img.shields.io/badge/build_step-none-6e5946)
![Fan made](https://img.shields.io/badge/fan-made-d24f43)

<a href="https://peak-passport.pages.dev"><img src="./showcase2.png" width="840" alt="PEAK Passport Maker showing a scout passport with a photo, name, passport number, Ascent 8 Scoutmaster sash and twelve biome stamps, next to the photo, identity and ascent controls" /></a>

[Make yours](https://peak-passport.pages.dev) · [Features](#features) · [How to use](#how-to-use) · [Ascents and stamps](#ascents-and-stamps) · [FAQ](#faq)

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

## FAQ

<details>
<summary><b>What is PEAK?</b></summary>

PEAK is a co-op climbing game by Aggro Crab and Landfall. You and your friends play lost nature scouts climbing a mysterious island's mountain to escape, through biomes like the Shore, Tropics, Alpine and Mesa. This passport maker is a fan project and isn't affiliated with either studio.

</details>

<details>
<summary><b>How do I make a PEAK passport?</b></summary>

Go to [peak-passport.pages.dev](https://peak-passport.pages.dev), add a screenshot of your scout, fill in your details, pick your ascent and stamps, then click **Download**. It takes about a minute.

</details>

<details>
<summary><b>How do I share my PEAK passport to my Instagram story?</b></summary>

Click **Share as Story** and pick a layout. On a phone, it opens the share sheet so you can post it straight to Instagram. On a computer, it downloads a 9:16 PNG you can upload.

</details>

<details>
<summary><b>Is my photo uploaded anywhere?</b></summary>

No. The passport is drawn in your browser, and your photo never leaves your device. The site counts visits with cookie-free Cloudflare Web Analytics and nothing else.

</details>

<details>
<summary><b>Is it free?</b></summary>

Yes, free and open source, with no sign-up and no watermark beyond the small "issued at" line on the passport.

</details>

## Run it locally

No build step. The whole site is three plain files in `public/`.

```sh
git clone https://github.com/mmvergara/peak-passport.git
cd peak-passport
open public/index.html   # or xdg-open on Linux
```

```
public/
├── index.html   page and controls
├── main.js      passport and story rendering (HTML canvas)
├── styles.css   styles
└── logo.svg     logo, plus favicon and touch icons
```

## Deploy

Hosted on [Cloudflare Pages](https://pages.cloudflare.com). Every push to `main` deploys automatically through GitHub Actions ([`.github/workflows/deploy.yml`](./.github/workflows/deploy.yml)), uploading only the `public/` folder.

To deploy by hand instead:

```sh
npm install
npx wrangler login   # once
npm run deploy
```

## Contributing

Issues and pull requests are welcome, whether it's a bug, a new stamp, or a new story layout. Keep it dependency-free: plain HTML, CSS and JavaScript.

## Credits

Made with ♥ by [@itscrownie](https://x.com/itscrownie).

Unofficial fan project. Not affiliated with Aggro Crab or Landfall. PEAK and its art belong to them.

<p align="center">see you at the summit 🏁</p>
