# -*- coding: utf-8 -*-
"""1회차 샘플 패키지 실행기 — 장비 한 대 Petri net.

모델 파일(models/*.mry)을 동봉 Mercury 6.2 + Java 8로 실행하고, 출력을
results/에 보존하며, 계획서의 해석 기준값과 자동 대조한다.

사용법:
    python3 run_sample.py            # 전체 모델 실행 + 검증
    python3 run_sample.py --list     # 모델/기준값 목록만 출력
    python3 run_sample.py --model single_machine_up_start

Java 8 위치는 환경변수 MERCURY_JAVA로 지정할 수 있으며, 지정하지 않으면
동봉 Java 8(src/srn_model/tools/extracted/java8)을 자동 탐지한다.
"""
import argparse, hashlib, json, subprocess, sys
from pathlib import Path

PKG = Path(__file__).resolve().parent
REPO = PKG.parents[1]
JAR = REPO / "src/srn_model/tools/extracted/environment/Mercury6.2.jar"


def rel(path):
    """기록용 경로 — 저장소 안이면 상대 경로, 밖이면 파일 이름만(개인 폴더 이름을 남기지 않는다)."""
    p = Path(path)
    return p.relative_to(REPO).as_posix() if p.is_relative_to(REPO) else p.name

# 계획서 검산 기준(강사용): 모델명, 시점, 기준값, 허용 절대오차.
# 수치해석 정밀도 10^-7이므로 허용오차는 그보다 살짝 여유 있게 잡는다.
EXPECTED = {
    ("single_machine_up_start", 10.0):   (0.939352, 5e-6),
    ("single_machine_down_start", 10.0): (0.606481, 5e-6),
    ("single_machine_up_start", 200.0):  (0.909091, 5e-6),
    ("single_machine_down_start", 200.0):(0.909091, 5e-6),
    ("curve_up", 10.0):                  (0.939352, 5e-6),
    ("curve_down", 10.0):                (0.606481, 5e-6),
}

def find_java():
    import os
    if os.environ.get("MERCURY_JAVA"):
        return Path(os.environ["MERCURY_JAVA"])
    cands = sorted((REPO / "src/srn_model/tools/extracted/java8").glob("*/Contents/Home/bin/java"))
    cands += sorted((REPO / "src/srn_model/tools/extracted/java8-linux").glob("*/bin/java"))
    if not cands:
        sys.exit("Java 8을 찾을 수 없습니다. MERCURY_JAVA를 지정하세요.")
    return cands[0]

def parse_results(text):
    out = []
    for ln in text.splitlines():
        if ln.startswith("RESULT,"):
            _, _, t, v = ln.split(",")
            out.append((float(t), float(v)))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", help="이 모델만 실행 (models/의 파일명에서 .mry 제외)")
    ap.add_argument("--list", action="store_true", help="실행하지 않고 목록만 출력")
    a = ap.parse_args()

    models = sorted((PKG / "models").glob("*.mry"))
    if a.model:
        models = [m for m in models if m.stem == a.model] or sys.exit(f"모델 없음: {a.model}")
    if a.list:
        for m in models:
            print(m.stem)
        return

    java = find_java()
    outdir = PKG / "results"
    outdir.mkdir(exist_ok=True)
    meta = {
        "java": rel(java),
        "java_version": subprocess.run([str(java), "-version"], capture_output=True, text=True).stderr.strip(),
        "jar": rel(JAR),
        "jar_sha256": hashlib.sha256(JAR.read_bytes()).hexdigest(),
        "commands": [],
    }
    all_rows = []
    for m in models:
        cmd = [str(java), "-Djava.awt.headless=true", "-Xmx2048m", "-jar", str(JAR), "-cli", str(m)]
        meta["commands"].append([rel(x) if Path(x).is_absolute() else x for x in cmd])
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=600, cwd=outdir)
        (outdir / f"{m.stem}_stdout.txt").write_text(proc.stdout)
        (outdir / f"{m.stem}_stderr.txt").write_text(proc.stderr)
        if proc.returncode != 0:
            print(f"[FAIL] {m.stem}: exit={proc.returncode}\n{proc.stderr[:400]}")
            all_rows.append((m.stem, None, None, None, "RUN-ERROR"))
            continue
        for t, v in parse_results(proc.stdout):
            key = (m.stem, t)
            if key in EXPECTED:
                ref, tol = EXPECTED[key]
                ok = "PASS" if abs(v - ref) <= tol else "FAIL"
                all_rows.append((m.stem, t, v, ref, ok))

    (outdir / "execution.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n")

    print(f"\n{'모델':<28}{'시점(h)':>8}{'실행값':>14}{'기준값':>12}  판정")
    fails = 0
    for name, t, v, ref, ok in all_rows:
        fails += ok != "PASS"
        print(f"{name:<28}{t:>8g}{v:>14.6f}{ref:>12.6f}  {ok}")
    print(f"\n실행 {len(models)}개 모델, 검증 {len(all_rows)}항목 중 PASS {len(all_rows)-fails}")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
