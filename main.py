import os

FORMULA = (
    "[Product], centered on [surface], lit from the [left/right] "
    "by soft window light, plain [color] backdrop, camera at "
    "[45 degrees/eye level/top-down], [85mm/50mm] lens look, one [prop] "
    "beside it, [mood] mood, clean e-commerce style, sharp focus, "
    "no text, no hands, no clutter."
)

EXAMPLE = (
    "Matte black water bottle, centered on wet slate, lit from "
    "the left by soft window light, plain warm-grey backdrop, camera at "
    "45 degrees, 85mm lens look, one melting ice cube beside it, "
    "calm morning mood, clean e-commerce style, sharp focus, "
    "no text, no hands, no clutter."
)

ENTRY = f'FORMULA: "{FORMULA}"\nEXAMPLE: "{EXAMPLE}"\n'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
