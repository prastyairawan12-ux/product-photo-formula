#!/usr/bin/env python3
"""Write the product photo prompt formula entry to /output/entry.txt.

The entry is one fill-in template (product, surface, background, prop,
lighting, angle, lens and style all locked as bracketed slots) plus one
filled example, 765 characters and 109 words in total.
"""
import os

ENTRY = """FORMULA: '[PRODUCT + color/material + detail], centered on [SURFACE] against [BACKGROUND], [PROP at edge, blurred], lit by [LIGHTING: large softbox left + white bounce right], shot [ANGLE: 45° three-quarter, eye-level], [LENS: 85mm, f/8], [STYLE: clean premium e-commerce], sharp label, true colors, soft contact shadow, negative space; no hands, text, watermark, extra objects, or warped shape.'
EXAMPLE: 'Matte terracotta ceramic mug with cream speckles, centered on pale oak against warm ivory backdrop, blurred linen at edge, large softbox left + white bounce right, 45° three-quarter eye-level, 85mm f/8, clean premium e-commerce, sharp glaze detail, true colors, soft contact shadow, negative space; no hands, text, watermark, extra objects, or warped shape.'"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 780, len(written)
    assert len(written.split()) < 120, len(written.split())
    print(f"wrote {path}: {len(written)} chars, {len(written.split())} words")


if __name__ == "__main__":
    main()
