# -*- coding: utf-8 -*-
"""1회차 덱 빌드 실행부."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Inches
import slides_a as A
import slides_b as B

OUT = "/Users/mingi_kyung/lectures/mercury-srn/slides/lecture01_first_petri_net.pptx"

def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    for i in range(1, 51):
        mod = A if i <= 25 else B
        getattr(mod, f"s{i:02d}")(prs)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    prs.save(OUT)
    print("slides:", len(prs.slides.__iter__.__self__._sldIdLst), "->", OUT)

if __name__ == "__main__":
    main()
