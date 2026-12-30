# -*- coding: utf-8 -*-
"""공통 Mercury CLI 실행기 — lectures/lectureNN/run_sample.py가 호출한다.

모델 stdout의 각 결과 행은 다음 통일 형식을 따른다(각 회차 모델이 이렇게 출력):
    RESULT,<tag>,<time>,<v0>[,<v1>,...]
정상상태만 계산하는 모델은 time 자리에 0을 출력한다.

CHECKS 항목: dict(model=파일stem, time=행의 시각, col=값 열(0=), ref=기준값, tol=허용오차, desc=설명)
사용법(각 회차 run_sample.py):
    sys.path에 common 추가 후
    run_mercury.main(__file__ 디렉터리, MODELS, CHECKS, title="N회차 샘플")
"""
import argparse, glob, hashlib, json, os, subprocess, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
JAR = REPO / "src/srn_model/tools/extracted/environment/Mercury6.2.jar"


def find_java():
    """MERCURY_JAVA 환경변수 → Linux java8-linux → macOS 동봉 java8 순 탐지."""
    env = os.environ.get("MERCURY_JAVA")
    if env and Path(env).exists():
        return Path(env)
    for pat in ("java8-linux/*/bin/java", "java8-linux/*/*/bin/java",
                "java8/*/Contents/Home/bin/java"):
        hits = sorted(glob.glob(str(REPO / "src/srn_model/tools/extracted" / pat)))
        if hits:
            return Path(hits[0])
    sys.exit("Java 8을 찾을 수 없습니다. MERCURY_JAVA=/path/to/java8/bin/java 를 지정하세요.")


def rel(path):
    """기록용 경로 — 저장소 안이면 상대 경로, 밖이면 파일 이름만(개인 폴더 이름을 남기지 않는다)."""
    p = Path(path)
    return p.relative_to(REPO).as_posix() if p.is_relative_to(REPO) else p.name


def parse_results(text):
    """stdout → [(tag, time, [values])]"""
    rows = []
    for ln in text.splitlines():
        if ln.startswith("RESULT,"):
            f = ln.strip().split(",")
            rows.append((f[1], float(f[2]), [float(v) for v in f[3:]]))
    return rows


def main(lecture_dir, models, checks, title="샘플 패키지", extra_check=None):
    """extra_check(rows_by_model) -> [(desc, ok_str)] : 파생 계산 검증(적분 등)."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", help="단일 모델만 실행")
    ap.add_argument("--list", action="store_true", help="모델/기준값 목록만 출력")
    ap.add_argument("--rerun", action="store_true",
                    help="results/ 이미 있어도 재실행(기본은 보존 결과 재검증)")
    a, _ = ap.parse_known_args()

    lec = Path(lecture_dir)
    outdir = lec / "results"
    if a.list:
        print(f"{title} — 모델 {len(models)}개, 검증 {len(checks)}항목")
        for m in models:
            print(f"  model: {m}")
        for c in checks:
            print(f"  check: {c['model']} t={c.get('time')} col={c.get('col', 0)} "
                  f"ref={c['ref']} — {c['desc']}")
        return 0

    java = find_java()
    outdir.mkdir(exist_ok=True)
    cmds = []
    rows_by_model = {}
    todo = [m for m in models if a.model in (None, m)]
    for m in todo:
        stdout_f = outdir / f"{m}_stdout.txt"
        if stdout_f.exists() and not a.rerun:
            text = stdout_f.read_text()
        else:
            cmd = [str(java), "-Djava.awt.headless=true", "-Xmx2048m",
                   "-jar", str(JAR), "-cli", str(lec / "models" / f"{m}.mry")]
            cmds.append(cmd)
            r = subprocess.run(cmd, cwd=outdir, capture_output=True, text=True, timeout=600)
            (outdir / f"{m}_stdout.txt").write_text(r.stdout)
            (outdir / f"{m}_stderr.txt").write_text(r.stderr)
            text = r.stdout
        rows_by_model[m] = parse_results(text)

    # 기록
    if cmds or not (outdir / "execution.json").exists():
        ver = subprocess.run([str(java), "-version"], capture_output=True, text=True).stderr.strip()
        (outdir / "execution.json").write_text(json.dumps({
            "java": rel(java), "java_version": ver, "jar": rel(JAR),
            "jar_sha256": hashlib.sha256(JAR.read_bytes()).hexdigest(),
            "commands": [[rel(x) if os.path.isabs(x) else x for x in c] for c in cmds],
        }, ensure_ascii=False, indent=2))

    # 검증
    fails = 0
    print(f"{title} — 검증 결과")
    for c in checks:
        m = c["model"]
        hit = None
        for tag, t, vals in rows_by_model.get(m, []):
            if abs(t - c["time"]) < 1e-9:
                hit = vals[c["col"]]
                break
        if hit is None:
            print(f"  FAIL  {m} t={c['time']} — 결과 행 없음 ({c['desc']})")
            fails += 1
            continue
        ok = abs(hit - c["ref"]) <= c.get("tol", 5e-6)
        print(f"  {'PASS' if ok else 'FAIL'}  {c['desc']}: 실행 {hit:.9f} / "
              f"기준 {c['ref']} (오차 {abs(hit-c['ref']):.2e})")
        if not ok:
            fails += 1
    if extra_check:
        for desc, ok_str, ok in extra_check(rows_by_model):
            print(f"  {'PASS' if ok else 'FAIL'}  {desc}: {ok_str}")
            if not ok:
                fails += 1
    print(f"{'전체 통과' if fails == 0 else f'{fails}항목 실패'} — "
          f"원본 기록: {outdir}")
    return 1 if fails else 0
