"""make.fun entry: Baccarat Rouge 540 Home Recipe, one DIY recipe.

Writes exactly one text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
no trailing newline, UTF-8, 1-1000 characters, mode 0644. Deterministic,
standard library only, no network, no input.
"""

import os
import stat

LINE = (
    "DIY Baccarat Rouge 540-inspired EDP, 50 ml at 20%. Get everything from a "
    "perfumery supplier. Concentrate (10 ml): saffron absolute 10% 24 drops, "
    "jasmine absolute 30 drops, amberwood 36 drops, ambergris tincture 3% 20 "
    "drops, fir balsam absolute 24 drops, cedarwood oil 24 drops, ethyl "
    "maltol 0.2 g, ambroxan 0.4 g, oakmoss absolute 8 drops, top up to 10 ml "
    "with perfumer's alcohol (95%). Mix in order: saffron, jasmine, amberwood, "
    "ambergris, fir balsam, cedar, ethyl maltol, ambroxan, oakmoss last. "
    "Macerate sealed in the dark 6 weeks, shake once a week. Dilute with 40 "
    "ml perfumer's alcohol for 50 ml at 20% EDP; rest 48 h, chill-filter if "
    "cloudy. Wear: 2 sprays on pulse points; settled when the alcohol edge "
    "fades and warm amber-saffron stays. Safety: patch-test on inner arm 24 "
    "h before wearing; alcohol is flammable, no flames, ventilate while "
    "mixing; store cool and dark, away from children; never wear the "
    "undiluted concentrate."
)

# The competition gate, checked at runtime so a later edit to LINE fails
# loudly instead of silently writing an invalid entry: 1-1000 UTF-8 chars,
# not whitespace-only, no trailing newline. The blend follows the public
# note spine: saffron-jasmine top, amberwood-ambergris heart, fir balsam,
# cedar, sugar (ethyl maltol), ambroxan and oakmoss base.
if not 1 <= len(LINE) <= 1000:
    raise ValueError("entry text must be 1-1000 characters")
if not LINE.strip():
    raise ValueError("entry text must not be whitespace-only")
if "\n" in LINE:
    raise ValueError("entry text must not contain a newline")
LINE.encode("utf-8")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
