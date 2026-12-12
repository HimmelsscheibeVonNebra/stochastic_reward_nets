# -*- coding: utf-8 -*-
"""2회차 덱 빌드 실행부."""
import os, sys
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "..", "common"))
import deck_lib as DL
DL.set_deck("2회차 · 시간 전이와 발화 경쟁", total=50)
sys.path.insert(0, _HERE)
from pptx import Presentation
from pptx.util import Inches
import slides_a as A
import slides_b as B

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(_HERE))),
                   "slides", "lecture02_race_of_timed_transitions.pptx")
SPLIT = 25   # slides_a: s01–s25, slides_b: s26–s50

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
