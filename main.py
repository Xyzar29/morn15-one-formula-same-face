#!/usr/bin/env python3
"""Write one reusable AI-image formula: same face, style and light every render."""
import os

ENTRY = """SAME FACE FORMULA:paste FACE+STYLE+LIGHT verbatim;vary[slots].
FACE Maya28:oval,wide cheekbones,narrow chin;almond brown eyes 1w-apart,thick straight brows;straight nose,full lower lip;olive porous skin,nose freckles,mole L-jaw;centre black jaw-bob.
STYLE+LIGHT:photoreal editorial85mm f/2.8;teal/amber/cream;key45°L,5600K,fill-2EV,warm rimR,low contrast,matte skin,35mm grain.
TEMPLATE:[FACE],[pose=3/4],[wardrobe=trench],[scene=market rain],[camera=waist],[mood=calm],[STYLE+LIGHT];swap slots;new face:rewrite FACE,freeze.
SCENES locks:1 trench/umbrella/market-rain 2 red kebaya/library close-up 3 denim/rooftop laughing;only these change.
FLOW seed4217:gen1 turnaround front/3/4/profile=ref sheet,lock identity;gen4,clearest=ref;ref.75,same seed(+1 pose),denoise.35-.45,upscale.NEG:lookalike,new hairline,plastic skin,extra fingers,neon,flash,text.
CHECK mole/freckles/eye-gap/brows/lips/bob=ref?key-L/5600K/palette/grain?5 fingers?No=reject;drift:ref.85,denoise.30,FACE-first;bleed:STYLE first."""

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    for name in ("entry.txt", "output"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(text)

if __name__ == "__main__":
    main()
