# Moonlit for Telegram

A theme for Telegram Desktop in night blue, gold and ivory, with a moonlit sky (crescent moon, aurora, stars) as the chat background.

![The moonlit sky used as the chat background](theme/background.jpg)

The chat background that comes with the theme.

The sky is a still picture here. A Telegram theme can only hold colours and one background picture, so nothing moves.

## What you need

- Telegram Desktop (any version that loads `.tdesktop-theme` files). I tried it on one Linux setup only.
- Only to rebuild the file yourself: `python3`. To redraw the sky picture: `node` and `chromium`.

## Install

```bash
git clone https://github.com/akiranai/telegram-moonlit
```

In Telegram: **Settings > Chat settings > Chat background > Choose from file**, pick `moonlit.tdesktop-theme` from the cloned folder, then **Keep changes**.

Telegram keeps its own copy of a theme once you press Keep changes. After you rebuild or update the file, load it again the same way.

Update: `git pull`, then load the file again.

## Remove

Settings > Chat settings > Chat background > **Use default color theme**.

## Known limits

- No movement, no fonts, no layout changes: Telegram themes cannot do that.
- A new Telegram version may add colour names this theme does not set, so a new part of the app may show a colour that does not fit. Everything still works. To fix: add the name to `theme/colors.template` using one of the roles used there (for example `{bg}` or `{accent}`), run `python3 tools/build.py`, and load the file again.
- Optional: if you use the Selene desktop shell (https://github.com/akiranai/Selene), `python3 tools/build.py --follow-selene` builds the theme with colours from its palette file `~/.config/selene/palette.json`.

## What is in here

- `moonlit.tdesktop-theme`: the file Telegram loads (colours plus the picture).
- `theme/colors.template`: every colour name, with the role it uses.
- `theme/background.jpg`: the still sky, 2560 by 1353 pixels. Made by `node tools/bake-sky.mjs <folder>`.
- `tools/build.py`: fills in the colours and packs the theme file.

## Licence

MIT, see `LICENSE`.
