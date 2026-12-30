# 2회차 샘플 패키지 — 시간 전이와 발화 경쟁

이론 교안: [THEORY.md](THEORY.md)

2회차 실습 "시간 전이와 발화 경쟁"의 모델·실행기·기록을 하나로 묶은 패키지.
슬라이드 덱(`slides/lecture02_race_of_timed_transitions.pptx`)에 인용한 모든
실제 실행값이 여기서 재현된다.

## 빠른 시작

```bash
cd lectures/lecture02
python3 run_sample.py            # 3개 모델 실행 + 기준값 자동 대조
python3 run_sample.py --list     # 모델/기준값 목록만
```

동봉 Mercury 6.2 JAR과 Java 8(Linux `java8-linux/` 또는 macOS 번들)을 자동
탐지한다. 위치가 다르면 `MERCURY_JAVA=/path/to/java8/bin/java python3 run_sample.py`.
공통 실행기는 `lectures/common/run_mercury.py`.

## 모델

| 파일 | 내용 |
|---|---|
| `models/race.mry` | Working→Fail1(delay 100h)/Fail2(delay 50h) 경쟁, 흡수 Down1·Down2. 시점 10–500h |
| `models/race_curve.mry` | 그래프용 0–250h, 5h 간격(슬라이드 35장) |
| `models/race25.mry` | Fail2 delay 50→25h 변경 실험(슬라이드 38–40장) |

```
SPN Race {
  place Working(tokens=1);  place Down1(tokens=0);  place Down2(tokens=0);
  timedTransition Fail1(inputs=[Working], outputs=[Down1], delay=100);
  timedTransition Fail2(inputs=[Working], outputs=[Down2], delay=50);
  metric p1 = transientAnalysis(time=evalTime, expression="P{#Down1=1}");
  ...
}
```

## 기준값 대조표 (run_sample.py가 자동 검증)

| 검증 항목 | 해석 기준값 | 실제 실행값 | 오차 |
|---|---:|---:|---:|
| t=200h P(Down1) → 1/3 | 0.332507 | 0.332506348 | 7.3e-7 |
| t=200h P(Down2) → 2/3 | 0.665014 | 0.665015063 | 9.0e-7 |
| t=500h P(Down1) | 1/3 | 0.333331098 | 2.2e-6 |
| t=500h P(Down2) | 2/3 | 0.666668738 | 2.1e-6 |
| race25 t=200h P(Down1) → 1/5 | 0.199991 | 0.199989763 | 1.2e-6 |
| race25 t=200h P(Down2) → 4/5 | 0.799964 | 0.799964936 | 1.3e-6 |

`run_sample.py`는 저장해 둔 실행값과의 재현성을 대조하고, 이 표는 해석식의 값과 비교한다.

첫 발화 확률 1/3·2/3은 rate 비 0.01:0.02의 정규화이고, 유한 시간 흡수
확률은 (k/3)(1−e^(−0.03t))로 접근한다. t=500h에 남은 이론 차이는 e^(−15)/3 ≈ 1.0e-7이므로, 표의 2e-6은 수치해석 오차다.

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture02_race_of_timed_transitions.pptx
```

공통 레이아웃 라이브러리는 `lectures/common/deck_lib.py`(1회차 라이브러리 +
범용 PN 그리기 `pn_model`, CTMC 상태그래프, 손계산 열 등). Mercury 화면은
`lectures/common/figs/`(공식 매뉴얼 추출 Figure). 덱은 총 50장 — 구성은
A 도입(1–5) / B 핵심 개념·전이율(6–10) / C 모델·손계산(11–19) /
D 설계·Mercury(20–31) / E 실행·결과(32–37) / F 비교·확장(38–43) / G 마무리(44–50).

## 비고

- 결과 파일 `results/`는 실제 실행 원본(stdout/stderr, execution.json).
  `T-TransientAnalysis.txt`는 Mercury가 마지막 실행마다 덮어쓴다.
- delay는 평균시간(h), rate는 그 역수(h⁻¹). 입력값 단위 착오가 이 회차의
  가장 흔한 오류(6장 참조).
