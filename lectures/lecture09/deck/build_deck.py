# -*- coding: utf-8 -*-
"""9회차 덱 빌드 실행부."""
import os, sys
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "..", "common"))
import deck_lib as DL
DL.set_deck("9회차 · 정상상태 보상으로 설계 비교", total=48)
sys.path.insert(0, _HERE)
from pptx import Presentation
from pptx.util import Inches
import slides_a as A
import slides_b as B

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(_HERE))),
                   "slides", "lecture09_design_comparison.pptx")
SPLIT = 24   # slides_a: s01–s24, slides_b: s25–s48

def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
    for i in range(1, DL.TOTAL + 1):
        mod = A if i <= SPLIT else B
        getattr(mod, f"s{i:02d}")(prs)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    prs.save(OUT)
    print("slides:", len(prs.slides._sldIdLst), "->", OUT)

if __name__ == "__main__":
    main()
