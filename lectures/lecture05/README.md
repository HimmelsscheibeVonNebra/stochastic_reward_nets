# 5회차 샘플 패키지 — 도달 가능 marking과 불변량

이론 교안: [THEORY.md](THEORY.md)

5회차 실습 "도달 가능 marking과 불변량"의 모델·실행기·기록을 하나로 묶은 패키지.
슬라이드 덱(`slides/lecture05_reachability_invariants.pptx`)에 인용한 모든 실제 실행값이 여기서 재현된다.

## 빠른 시작

```bash
cd lectures/lecture05
python3 run_sample.py            # 모델 실행 + 기준값 자동 대조
python3 run_sample.py --list     # 모델/기준값 목록만
```

동봉 Mercury 6.2 JAR과 Java 8(Linux `java8-linux/` 또는 macOS 번들)을 자동
탐지한다. 위치가 다르면 `MERCURY_JAVA=/path/to/java8/bin/java python3 run_sample.py`.
공통 실행기는 `lectures/common/run_mercury.py`.

## 모델

| 파일 | 내용 |
|---|---|
| models/shared2.mry | 정상 모델(4회차와 동일 net) |
| models/shared2_broken.mry | 오류 모델 — Repair가 Repairman을 반환하지 않음 |
| models/broken_curve.mry | 오류 모델 과도 감쇠, t=50–2000h |

## 기준값 대조표 (run_sample.py가 자동 검증)

| 검증 항목 | 값 |
|---|---|
| 정상 모델 P{#Up>0} | 0.983606550 |
| 오류 모델 최종 P{#Up>0} | 0 (흡수 — t=2000h에서 0) |
| 오류 모델 t=1000h | 0.000190586 |

marking 열거(정상 3개·오류 6개)와 P-불변량은 덱에서 손으로 유도한다.

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture05_reachability_invariants.pptx
```

공통 레이아웃 라이브러리는 `lectures/common/deck_lib.py`, Mercury 화면은
`lectures/common/figs/`(공식 매뉴얼 추출 Figure). 덱은 총 50장 — A(1–5) / B(6–10) / C(11–19) / D(20–31) / E(32–41) / F·G·H.

## 비고

- 결과 파일 `results/`는 실제 실행 원본(stdout/stderr, execution.json).
- 1회차 README(lectures/lecture01/README.md)의 관례(원본 보존, 오차 기록)를 따른다.
