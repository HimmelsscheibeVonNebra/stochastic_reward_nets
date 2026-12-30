# 12회차 샘플 패키지 — 과도 시뮬레이션과 신뢰구간

이론 교안: [THEORY.md](THEORY.md)

12회차 실습 "과도 시뮬레이션과 신뢰구간"의 모델·실행기·기록을 하나로 묶은
패키지. 슬라이드 덱(`slides/lecture12_transient_simulation_ci.pptx`)에 인용한
모든 실행값이 여기서 재현된다.

## 구조 (이 회차의 핵심 설계)

이 패키지에서 Mercury CLI의 `transientSimulation`은 신뢰할 수 없어(초기 marking
반영이 불명확) 사용하지 않는다. 대신

- **Mercury 수치해석 = 참값** — `models/surv_ref.mry`의 transientAnalysis
- **Python 몬테카를로 = 시뮬레이션** — `run_sample.py`가 지수 표본 N개로
  생존여부 시행을 뽑아 추정값과 95% Wilson 신뢰구간을 계산한다(시드 고정
  20261108)

의 대조 구조로 시뮬레이션을 가르친다.

## 빠른 시작

```bash
cd lectures/lecture12
python3 run_sample.py            # Mercury 참값 + 몬테카를로 3종 + 자동 대조
python3 run_sample.py --list     # 모델/기준값 목록만
```

동봉 Mercury 6.2 JAR과 Java 8을 자동 탐지한다.
공통 실행기는 `lectures/common/run_mercury.py`.

## 모델과 시뮬레이션

| 파일 | 내용 |
|---|---|
| `models/surv_ref.mry` | 11회차 무수리 모델(λ=0.01). 시점 50–400h — t=100h 행이 참값 |
| `run_sample.py` | 몬테카를로 N=100/1000/10000 — 지수 표본 > 100h 판정, 비율, Wilson CI |

```
T, LAM, SEED = 100.0, 0.01, 20261108
for n in (100, 1000, 10000):
    rng = random.Random(SEED)
    k = sum(1 for _ in range(n) if rng.expovariate(LAM) > T)
    lo, hi = wilson(k, n)     # 95% Wilson 구간
```

## 기준값 대조표 (run_sample.py 출력, 시드 20261108)

| 항목 | 해석 기준값 | 실제 실행값 | 판정 |
|---|---:|---:|---|
| 참값(수치해석) t=100h | e^(−1) = 0.367879 | 0.367880 | 일치(1.3e-7, 수치 정밀도) |
| MC N=100 | — | 추정 0.4300, CI[0.3373, 0.5278], 폭 0.1905 | 참값 포함 |
| MC N=1000 | — | 추정 0.3610, CI[0.3318, 0.3912], 폭 0.0594 | 참값 포함 |
| MC N=10000 | — | 추정 0.3673, CI[0.3579, 0.3768], 폭 0.0189 | 참값 포함 |
| 폭 비 (N 100배) | 예상 1/10 (√N 법칙) | 0.0189/0.1905 = 1/10.1 | 일치 |

N=100의 편차 +0.062는 σ=√(p(1−p)/N)≈0.048의 약 1.3σ — 통계적 흔들림의
정상 범위다. 95%는 "구간"이 아니라 "구간을 만드는 방법"의 성질(100개 중
약 95개가 참값을 덮는다)임이 개념 포인트.

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture12_transient_simulation_ci.pptx
```

공통 레이아웃 라이브러리는 `lectures/common/deck_lib.py`, Mercury 화면은
`lectures/common/figs/`. 덱은 총 50장 — 구성은 A 도입(1–5) /
B 시뮬레이션·CI 개념(6–10) / C 실험 설계·손계산·Wilson(11–19) /
D 파이프라인·코드(20–29) / E 실행·결과·√N 검산(30–41) /
F 반복 관점·커버리지(42–47) / G·H 마무리(48–50). (덱의 섹션 표기는
D=설계, F=실행과 결과, G=비교·확장, H=마무리 라벨을 사용)

## 비고

- 결과 파일 `results/`는 실제 실행 원본(stdout, execution.json).
  몬테카를로 값은 시드가 고정되어 어디서나 같게 재현된다.
- 시뮬레이션 보고 관례 — 추정값 + CI + N + 시드 + 신뢰수준을 함께 기록.
  참값(수치해석)은 결정론적, MC 추정은 통계량이라는 구분을 표에 명시한다.
- 시드 변형 반복 실험(coverage)은 덱 42장의 변형 코드 참고 — 과제용.
