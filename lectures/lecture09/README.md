# 9회차 샘플 패키지 — 정상상태 보상으로 설계 비교

이론 교안: [THEORY.md](THEORY.md)

9회차 실습 "정상상태 보상으로 설계 비교"의 모델·실행기·기록을 하나로 묶은 패키지.
슬라이드 덱(`slides/lecture09_design_comparison.pptx`)에 인용한 모든 실제 실행값이 여기서 재현된다.

## 빠른 시작

```bash
cd lectures/lecture09
python3 run_sample.py            # 모델 실행 + 기준값 자동 대조
python3 run_sample.py --list     # 모델/기준값 목록만
```

동봉 Mercury 6.2 JAR과 Java 8(Linux `java8-linux/` 또는 macOS 번들)을 자동
탐지한다. 위치가 다르면 `MERCURY_JAVA=/path/to/java8/bin/java python3 run_sample.py`.
공통 실행기는 `lectures/common/run_mercury.py`.

## 모델

| 파일 | 내용 |
|---|---|
| models/shared2_r1.mry | 수리 인력 1명 |
| models/shared2_r2.mry | 수리 인력 2명 — place Repairman(tokens=2) 한 줄 차이 |

## 기준값 대조표 (run_sample.py가 자동 검증)

| 검증 항목 | 인력 1 | 인력 2 |
|---|---|---|
| 한 대 이상 작동 | 0.983606550 | 0.991735533 |
| 평균 작동 대수 | 1.803278674 | 1.818181811 |
| π(전원 고장) | 0.016393450 | 0.008264467 |

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture09_design_comparison.pptx
```

공통 레이아웃 라이브러리는 `lectures/common/deck_lib.py`, Mercury 화면은
`lectures/common/figs/`(공식 매뉴얼 추출 Figure). 덱은 총 48장 — A(1–5) / B(6–10) / C(11–19) / D(20–28) / E(29–38) / F·G·H — 총 48장.

## 비고

- 결과 파일 `results/`는 실제 실행 원본(stdout/stderr, execution.json).
- 1회차 README(lectures/lecture01/README.md)의 관례(원본 보존, 오차 기록)를 따른다.
