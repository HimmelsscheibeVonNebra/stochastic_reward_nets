# 3회차 샘플 패키지 — 즉시 전이의 가중치와 우선순위

이론 교안: [THEORY.md](THEORY.md)

3회차 실습 "즉시 전이의 가중치와 우선순위"의 모델·실행기·기록을 하나로 묶은 패키지.
슬라이드 덱(`slides/lecture03_immediate_weight_priority.pptx`)에 인용한 모든 실제 실행값이 여기서 재현된다.

## 빠른 시작

```bash
cd lectures/lecture03
python3 run_sample.py            # 모델 실행 + 기준값 자동 대조
python3 run_sample.py --list     # 모델/기준값 목록만
```

동봉 Mercury 6.2 JAR과 Java 8(Linux `java8-linux/` 또는 macOS 번들)을 자동
탐지한다. 위치가 다르면 `MERCURY_JAVA=/path/to/java8/bin/java python3 run_sample.py`.
공통 실행기는 `lectures/common/run_mercury.py`.

## 모델

| 파일 | 내용 |
|---|---|
| models/branch_weight.mry | Ready→(timed delay=1)→Choice→즉시 GoA(w=1)/GoB(w=3). t=1–20 |
| models/branch_equal.mry | 가중치 1:1 변형 |
| models/branch_priority.mry | GoB priority=2 변형 — 독식 확인 |

## 기준값 대조표 (run_sample.py가 자동 검증)

| 검증 항목 | 해석 기준값 | 실제 실행값(t=20h) |
|---|---|---|
| 가중치 1:3 P(A) | 1/4 | 0.249999875 |
| 가중치 1:3 P(B) | 3/4 | 0.750000124 |
| 가중치 1:1 P(A)=P(B) | 1/2 | 0.499999999 |
| priority=2 P(B) | 1 | 0.999999999 |

즉시 전이 분기 확률은 stationaryAnalysis가 결정적 폴백을 보여 CLI에서는 transient(t→충분히 큼)로 읽는다(덱 32장 참조).

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture03_immediate_weight_priority.pptx
```

공통 레이아웃 라이브러리는 `lectures/common/deck_lib.py`, Mercury 화면은
`lectures/common/figs/`(공식 매뉴얼 추출 Figure). 덱은 총 50장 — A 도입(1–5) / B 핵심 개념(6–10) / C 손계산(11–19) / D 설계·모델 만들기(20–31) / E 실행과 결과(32–41) / F 비교·확장 / G·H 정리·마무리.

## 비고

- 결과 파일 `results/`는 실제 실행 원본(stdout/stderr, execution.json).
- 1회차 README(lectures/lecture01/README.md)의 관례(원본 보존, 오차 기록)를 따른다.
