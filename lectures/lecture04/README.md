# 4회차 샘플 패키지 — 공유 자원과 동시성

이론 교안: [THEORY.md](THEORY.md)

4회차 실습 "공유 자원과 동시성"의 모델·실행기·기록을 하나로 묶은 패키지.
슬라이드 덱(`slides/lecture04_shared_repairman.pptx`)에 인용한 모든 실제 실행값이 여기서 재현된다.

## 빠른 시작

```bash
cd lectures/lecture04
python3 run_sample.py            # 모델 실행 + 기준값 자동 대조
python3 run_sample.py --list     # 모델/기준값 목록만
```

동봉 Mercury 6.2 JAR과 Java 8(Linux `java8-linux/` 또는 macOS 번들)을 자동
탐지한다. 위치가 다르면 `MERCURY_JAVA=/path/to/java8/bin/java python3 run_sample.py`.
공통 실행기는 `lectures/common/run_mercury.py`.

## 모델

| 파일 | 내용 |
|---|---|
| models/shared2.mry | 장비 2대(Up tokens=2)·수리 인력 1명. Fail/Repair InfiniteServer. 정상상태 지표 5종 |
| models/shared2_curve.mry | 과도 곡선 P{#Up>0}, t=1–200h |
| models/inhibit_ok.mry | inhibitor 해제(Block=0) — 분기 50/50 |
| models/inhibit_blocked.mry | inhibitor 작동(Block=1) — GoA 차단 |

## 기준값 대조표 (run_sample.py가 자동 검증)

| 검증 항목 | 해석 기준값 | 실제 실행값 |
|---|---|---|
| 한 대 이상 작동 P{#Up>0} | 0.983607 | 0.983606550 |
| 평균 작동 대수 E{#Up} | 1.803279 | 1.803278674 |
| π(#Up=2/1/0) | 0.819672/0.163934/0.016393 | 0.819672/0.163934/0.016393 |
| inhibitor 차단 P(A) | 0 | 0 |

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture04_shared_repairman.pptx
```

공통 레이아웃 라이브러리는 `lectures/common/deck_lib.py`, Mercury 화면은
`lectures/common/figs/`(공식 매뉴얼 추출 Figure). 덱은 총 52장 — A(1–5) / B(6–10) / C(11–19) / D(20–31) / E(32–41) / F·G·H — 총 52장.

## 비고

- 결과 파일 `results/`는 실제 실행 원본(stdout/stderr, execution.json).
- 1회차 README(lectures/lecture01/README.md)의 관례(원본 보존, 오차 기록)를 따른다.
