# 10회차 샘플 패키지 — 과도해석과 누적 보상

이론 교안: [THEORY.md](THEORY.md)

10회차 실습 "과도해석과 누적 보상"의 모델·실행기·기록을 하나로 묶은 패키지.
슬라이드 덱(`slides/lecture10_transient_rewards.pptx`)에 인용한 모든 실제 실행값이 여기서 재현된다.

## 빠른 시작

```bash
cd lectures/lecture10
python3 run_sample.py            # 모델 실행 + 기준값 자동 대조
python3 run_sample.py --list     # 모델/기준값 목록만
```

동봉 Mercury 6.2 JAR과 Java 8(Linux `java8-linux/` 또는 macOS 번들)을 자동
탐지한다. 위치가 다르면 `MERCURY_JAVA=/path/to/java8/bin/java python3 run_sample.py`.
공통 실행기는 `lectures/common/run_mercury.py`.

## 모델

| 파일 | 내용 |
|---|---|
| models/points_down.mry | 고장 시작 시점 확률, t=1–20h |
| models/curve_down.mry | 0–40h 1h, 40–60h 2h 간격 곡선(51점) |
| models/grid_fine.mry | 0–10h 0.1h 간격(101점) — 수치 적분용 |

## 기준값 대조표 (run_sample.py가 자동 검증)

| 검증 항목 | 해석 기준값 | 실제 실행값 |
|---|---|---|
| t=10h 작동 확률 | 0.606481 | 0.606480812 |
| 기대 가동시간(1h 격자 Simpson) | 3.577447h | 3.577442h |
| 기대 가동시간(0.1h 격자 Simpson) | 3.577447h | 3.577447h |

적분 검산은 run_sample.py의 extra_check가 곡선 데이터로 직접 계산한다.

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture10_transient_rewards.pptx
```

공통 레이아웃 라이브러리는 `lectures/common/deck_lib.py`, Mercury 화면은
`lectures/common/figs/`(공식 매뉴얼 추출 Figure). 덱은 총 52장 — A(1–5) / B(6–10) / C(11–19) / D(20–31) / E(32–45: 계획서 시범 구성 36–43 포함) / F·G·H — 총 52장.

## 비고

- 결과 파일 `results/`는 실제 실행 원본(stdout/stderr, execution.json).
- 1회차 README(lectures/lecture01/README.md)의 관례(원본 보존, 오차 기록)를 따른다.
