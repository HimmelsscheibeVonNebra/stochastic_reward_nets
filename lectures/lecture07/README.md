# 7회차 샘플 패키지 — 정상상태 분포

이론 교안: [THEORY.md](THEORY.md)

7회차 실습 "정상상태 분포"의 모델·실행기·기록을 하나로 묶은 패키지.
슬라이드 덱(`slides/lecture07_stationary_distribution.pptx`)에 인용한 모든 실제 실행값이 여기서 재현된다.

## 빠른 시작

```bash
cd lectures/lecture07
python3 run_sample.py            # 모델 실행 + 기준값 자동 대조
python3 run_sample.py --list     # 모델/기준값 목록만
```

동봉 Mercury 6.2 JAR과 Java 8(Linux `java8-linux/` 또는 macOS 번들)을 자동
탐지한다. 위치가 다르면 `MERCURY_JAVA=/path/to/java8/bin/java python3 run_sample.py`.
공통 실행기는 `lectures/common/run_mercury.py`.

## 모델

| 파일 | 내용 |
|---|---|
| models/steady_delay10.mry | 단일 장비, 수리 delay=10 — stationaryAnalysis direct/iterative |
| models/steady_delay20.mry | 수리 delay=20 |
| models/steady_curve.mry | 두 모델 과도 수렴 곡선, t=10–400h |

## 기준값 대조표 (run_sample.py가 자동 검증)

| 검증 항목 | 해석 기준값 | 실제 실행값(direct) |
|---|---|---|
| delay=10 π(Up) | 10/11 = 0.909091 | 0.9090909090909091 |
| delay=20 π(Up) | 5/6 = 0.833333 | 0.8333333333333334 |
| iterative 일치 | 동일 | 오차 2.3e-14, 3.4e-14 |

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture07_stationary_distribution.pptx
```

공통 레이아웃 라이브러리는 `lectures/common/deck_lib.py`, Mercury 화면은
`lectures/common/figs/`(공식 매뉴얼 추출 Figure). 덱은 총 50장 — A(1–5) / B(6–10) / C(11–19) / D(20–29) / E(30–41) / F·G·H.

## 비고

- 결과 파일 `results/`는 실제 실행 원본(stdout/stderr, execution.json).
- 1회차 README(lectures/lecture01/README.md)의 관례(원본 보존, 오차 기록)를 따른다.
