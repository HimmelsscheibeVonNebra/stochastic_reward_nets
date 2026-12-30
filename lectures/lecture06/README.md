# 6회차 샘플 패키지 — SPN에서 CTMC로

이론 교안: [THEORY.md](THEORY.md)

6회차 실습 "SPN에서 CTMC로"의 모델·실행기·기록을 하나로 묶은 패키지.
슬라이드 덱(`slides/lecture06_from_spn_to_ctmc.pptx`)에 인용한 모든 실제 실행값이 여기서 재현된다.

## 빠른 시작

```bash
cd lectures/lecture06
python3 run_sample.py            # 모델 실행 + 기준값 자동 대조
python3 run_sample.py --list     # 모델/기준값 목록만
```

동봉 Mercury 6.2 JAR과 Java 8(Linux `java8-linux/` 또는 macOS 번들)을 자동
탐지한다. 위치가 다르면 `MERCURY_JAVA=/path/to/java8/bin/java python3 run_sample.py`.
공통 실행기는 `lectures/common/run_mercury.py`.

## 모델

| 파일 | 내용 |
|---|---|
| models/branch_vs_direct.mry | Branch(timed+즉시 분기)와 Direct(유효 전이율 직결)를 한 파일에서 t=1,2,5,10 비교 |

## 기준값 대조표 (run_sample.py가 자동 검증)

| 시각 | 분기 모델 P(A) | 직결 모델 P(A) | 차이 |
|---|---|---|---|
| 1 | 0.15803013500000002 | 0.15803013500000002 | 0 |
| 5 | 0.248315485 | 0.248315485 | 0 |
| 10 | 0.249988589 | 0.249988589 | 0 |

유효 전이율 λ/4=0.25, 3λ/4=0.75의 Q 행렬 유도는 덱 C섹션(steps_calc·qm).

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture06_from_spn_to_ctmc.pptx
```

공통 레이아웃 라이브러리는 `lectures/common/deck_lib.py`, Mercury 화면은
`lectures/common/figs/`(공식 매뉴얼 추출 Figure). 덱은 총 50장 — A(1–5) / B(6–10) / C(11–19) / D(20–29) / E(30–41) / F·G·H.

## 비고

- 결과 파일 `results/`는 실제 실행 원본(stdout/stderr, execution.json).
- 1회차 README(lectures/lecture01/README.md)의 관례(원본 보존, 오차 기록)를 따른다.
