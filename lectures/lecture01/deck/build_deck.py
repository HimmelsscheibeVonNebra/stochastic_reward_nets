# -*- coding: utf-8 -*-
"""1회차 덱 빌드 실행부."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Inches
import slides_a as A
import slides_b as B

# 덱 디렉터리(lectures/lecture01/deck)에서 저장소 루트를 거쳐 slides/로.
_DECK = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(_DECK))),
                   "slides", "lecture01_first_petri_net.pptx")
TOTAL = 55          # deck_lib.TOTAL과 일치
SPLIT_A = 30        # slides_a: s01–s30, slides_b: s31–s55

def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    for i in range(1, TOTAL + 1):
        mod = A if i <= SPLIT_A else B
        getattr(mod, f"s{i:02d}")(prs)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    prs.save(OUT)
    print("slides:", len(prs.slides.__iter__.__self__._sldIdLst), "->", OUT)

if __name__ == "__main__":
    main()
