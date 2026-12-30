# 11회차 샘플 패키지 — 흡수와 최초 도달

이론 교안: [THEORY.md](THEORY.md)

11회차 실습 "흡수와 최초 도달"의 모델·실행기·기록을 하나로 묶은 패키지.
슬라이드 덱(`slides/lecture11_absorption_first_passage.pptx`)에 인용한 모든
실제 실행값이 여기서 재현된다.

## 빠른 시작

```bash
cd lectures/lecture11
python3 run_sample.py            # 3개 모델 실행 + 기준값 자동 대조
python3 run_sample.py --list     # 모델/기준값 목록만
```

동봉 Mercury 6.2 JAR과 Java 8(Linux `java8-linux/` 또는 macOS 번들)을 자동
탐지한다. 위치가 다르면 `MERCURY_JAVA=/path/to/java8/bin/java python3 run_sample.py`.
공통 실행기는 `lectures/common/run_mercury.py`.

## 모델

| 파일 | 내용 |
|---|---|
| `models/norep_up.mry` | 무수리 Up→Down(delay 100h). 생존확률 P{#Up=1}=exp(−0.01t). 시점 50–400h 6개 |
| `models/norep_curve.mry` | 그래프용 0–500h, 25h 간격 17점(슬라이드 32·35장) |
| `models/rep_up.mry` | 대조용 — Repair(delay 10h) 추가. 시점 가용도가 10/11로 수렴(슬라이드 42–45장) |

```
SPN NoRep {
  place Up(tokens=1);  place Down(tokens=0);
  timedTransition Fail(inputs=[Up], outputs=[Down], delay=100);
  metric surv = transientAnalysis(time=evalTime, expression="P{#Up=1}");
  ...
}
```

수리 전이가 없으므로 Down은 흡수 상태(활성 전이 없음)이고 P{#Up=1}의 의미는
생존확률 S(t)=P(첫 고장>t)가 된다. 같은 지표식이 rep_up(순환)에서는 시점
가용도가 된다는 구분이 이 회차의 핵심 개념이다.

## 기준값 대조표 (run_sample.py가 자동 검증)

| 검증 항목 | 해석 기준값 | 실제 실행값 | 오차 |
|---|---:|---:|---:|
| norep t=100h 생존 = e^(−1) | 0.367879 | 0.367880 | <1.3e-7 (수치 정밀도) |
| norep t=200h 생존 = e^(−2) | 0.135335 | 0.135335 | 0 |
| norep t=400h 생존 = e^(−4) | 0.018316 | 0.018315 | 4.9e-7 |
| norep_curve t=300h = e^(−3) | 0.049787 | 0.049787 | 0 |
| rep t=400h → 10/11 수렴 | 0.909091 | 0.909091 | <1e-9 |

무수리 생존확률은 exp(−λt)의 닫힌해와 소수 6자리 일치한다(2상태 흡수 CTMC의
정확해). 반감기 ln2/λ=69.31h, MTTF=1/λ=100h(곡선 면적, 사다리꼴 근사 100.6h).

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture11_absorption_first_passage.pptx
```

공통 레이아웃 라이브러리는 `lectures/common/deck_lib.py`, Mercury 화면은
`lectures/common/figs/`(공식 매뉴얼 추출 Figure). 덱은 총 50장 — 구성은
A 도입(1–5) / B 핵심 개념·흡수·최초 도달·가용도 구분(6–10) /
C 모델·손계산 e^(−λt)(11–19) / D 설계·Mercury(20–29) /
E 실행·결과·곡선(30–41) / F 수리 추가 비교·운명 대비(42–47) / G·H 마무리(48–50).

## 비고

- 결과 파일 `results/`는 실제 실행 원본(stdout/stderr, execution.json).
  `T-TransientAnalysis.txt`는 Mercury가 마지막 실행마다 덮어쓴다.
- delay=평균시간(h), rate=1/delay(h⁻¹). 무수리 모델의 P{#Up=1}은
  생존확률, 수리 있는 모델의 같은 식은 시점 가용도 — 보고서에 지표의
  의미를 문장으로 적는다(덱 8장·46장).
