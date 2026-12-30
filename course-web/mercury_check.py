#!/usr/bin/env python3
"""주차 폴더의 model.mry 를 실제 Mercury 6.2 로 실행해 model.expected 와 견준다.

    python3 mercury_check.py [weekNN …]

model.mry 는 결과를  println("RESULT,<이름>,<시각 또는 0>,"..값..","..값)  꼴로 낸다.
model.expected 에는 같은 줄을 해석식이나 lab.py 로 구한 값으로 적는다 (# 은 주석). 상대 오차 1e-5 또는 절대 오차 1e-7 까지 허용한다.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "lectures/common"))
import run_mercury as rm  # noqa: E402

bad = 0
for d in ([HERE / a for a in sys.argv[1:]] or sorted(HERE.glob("week[0-9][0-9]"))):
    want = rm.parse_results((d / "model.expected").read_text())
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run([str(rm.find_java()), "-Djava.awt.headless=true", "-Xmx1024m", "-jar", str(rm.JAR), "-cli",
                            str(d / "model.mry")], capture_output=True, text=True, timeout=300, cwd=tmp)
    got = {(t, x): v for t, x, v in rm.parse_results(r.stdout)}
    worst, miss = 0.0, []
    for t, x, v in want:
        g = got.get((t, x))
        if g is None or len(g) != len(v):
            miss.append(f"{t} t={x}: 결과 {g}")
            continue
        for a, b in zip(g, v):
            e = abs(a - b) / max(abs(b), 1e-9) if b else abs(a)
            worst = max(worst, e)
            if e > 1e-5 and abs(a - b) > 1e-7:
                miss.append(f"{t} t={x}: Mercury {a} / 기대 {b}")
    bad += bool(miss)
    print(f"{d.name}: {'FAIL' if miss else 'PASS'} {len(want)}줄, 가장 큰 상대 오차 {worst:.1e}")
    for m in miss:
        print("   ", m)
    if miss and not got:
        print(r.stdout[-800:], r.stderr[-800:])
sys.exit(1 if bad else 0)
