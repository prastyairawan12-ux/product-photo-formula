# product-photo-formula

[![Bounty](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) [![Rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/prastyairawan12-ux/product-photo-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) [![Reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/prastyairawan12-ux/product-photo-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for [The Product Photo Prompt Formula](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) on make.fun: one reusable fill-in prompt formula plus one filled example that turns any small product into a studio-quality e-commerce photo.

## The entry

> FORMULA: '[PRODUCT + color/material + detail], centered on [SURFACE] against [BACKGROUND], [PROP at edge, blurred], lit by [LIGHTING: large softbox left + white bounce right], shot [ANGLE: 45° three-quarter, eye-level], [LENS: 85mm, f/8], [STYLE: clean premium e-commerce], sharp label, true colors, soft contact shadow, negative space; no hands, text, watermark, extra objects, or warped shape.'
> EXAMPLE: 'Matte terracotta ceramic mug with cream speckles, centered on pale oak against warm ivory backdrop, blurred linen at edge, large softbox left + white bounce right, 45° three-quarter eye-level, 85mm f/8, clean premium e-commerce, sharp glaze detail, true colors, soft contact shadow, negative space; no hands, text, watermark, extra objects, or warped shape.'

765 characters, 109 words — inside the 1–780 character gate and under the 120-word limit. Every photographic decision is a locked slot (product, surface, background, prop, lighting, angle, lens, style), the quality guards are fixed (sharp label, true colors, soft contact shadow, negative space), and the negative list bans hands, text, watermarks, extra objects and warped shapes, so a seller only swaps the bracketed parts and keeps the studio look.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the exact entry text to `/output/entry.txt` as UTF-8, sets mode 0644, then reads it back and verifies the character and word counts before exiting.
