# -*- coding: utf-8 -*-
"""4회차 덱 빌드 실행부."""
import os, sys
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "..", "common"))
import deck_lib as DL
DL.set_deck("4회차 · 공유 자원과 동시성", total=52,
            sec={"A": "도입", "B": "핵심 개념", "C": "기초·손계산", "D": "설계·모델 만들기",
                 "E": "실행과 결과", "F": "비교·확장", "G": "정리", "H": "마무리"})
sys.path.insert(0, _HERE)
from pptx import Presentation
from pptx.util import Inches
import slides_a as A
import slides_b as B

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(_HERE))),
                   "slides", "lecture04_shared_repairman.pptx")
SPLIT = 26   # slides_a: s01–s26, slides_b: s27–s52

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
