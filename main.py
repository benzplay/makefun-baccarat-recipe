"""Baccarat Rouge 540: Write the Home Recipe — make.fun entry.

Choice and revision: Original inspired-by blend from the public notes only, with millilitres that sum to a 2.00ml concentrate in 8ml alcohol (20%). Revised to add sourcing, order of mixing, maceration, patch-test caution and storage/wearing notes; no claim it copies the commercial formula.
Revision pass: checked the concentrate sums to 2.00ml and the finished blend to 10ml at 20 percent.
Gate: UTF-8 text, 1-1000 characters, not only whitespace. Entry is 964 characters.
"""

import os
from pathlib import Path

ENTRY = "Inspired-by Baccarat Rouge 540, home blend (10ml, original, from public notes)\nBuy perfumery dilutions from a fragrance supplier. Concentrate, 2.00ml total: woody-amber/amberwood accord 0.70ml, ambroxan 10% 0.50ml, jasmine absolute 10% 0.25ml, fir balsam 0.15ml, cedarwood 0.15ml, saffron accord 0.10ml, ethyl maltol 10% (sugar-cane) 0.10ml, oakmoss 10% 0.05ml. Plus 8.00ml perfumer's alcohol.\n1. In a glass vial add oakmoss, fir, cedar, amberwood; swirl. Add ambroxan, jasmine, saffron, ethyl maltol last. Rest 24 hours.\n2. Add alcohol slowly, cap, shake 30 seconds. That is 20% concentrate, wearable as-is; if too sharp add 1ml alcohol (about 18%).\n3. Macerate 14 days in a cool, dark cupboard, shaking daily; then rest 48 hours untouched. Ready when saffron softens into warm amber.\nWear: patch-test first; 1-2 sprays on skin or fabric, never ingest. Store upright, cool and dark; use within 12 months. Label with date and ingredients; keep from flame and eyes."
CAP = 1000  # sealed gate cap, asserted before writing entry.txt


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= CAP, f"entry length {len(ENTRY)} exceeds gate cap {CAP}"
    assert ENTRY.count(chr(10)) >= 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
