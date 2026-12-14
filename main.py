#!/usr/bin/env python3
"""The Product Photo Prompt Formula — writes the entry to /output/entry.txt."""

import os

ENTRY = (
    "FORMULA (swap only [PRODUCT], keep the rest): E-commerce studio photo of "
    "[PRODUCT: material+color], centered, filling 80% of square frame, on "
    "[BACKGROUND: seamless warm-white], [ANGLE: eye-level three-quarter], "
    "[LENS: 85mm, f/8], [LIGHT: big softbox upper-left, fill card right, soft "
    "shadow below], [STYLE: premium catalog, true colors, sharp label, "
    "clean reflections]. No hands, props, text, watermark, distortion.\n"
    "EXAMPLE: E-commerce studio photo of matte amber glass serum dropper "
    "bottle, black cap, cream label, centered, filling 80% of square frame, "
    "seamless warm-white background, eye-level three-quarter, 85mm f/8, big "
    "softbox upper-left, fill card right, soft shadow below, premium "
    "catalog style, true colors, sharp label."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(path)


if __name__ == "__main__":
    main()
