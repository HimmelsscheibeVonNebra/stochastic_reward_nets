# 13회차 샘플 패키지 — 정상상태 시뮬레이션과 워밍업

이론 교안: [THEORY.md](THEORY.md)

13회차 실습 "정상상태 시뮬레이션과 워밍업"의 모델·실행기·기록을 하나로 묶은
패키지. 슬라이드 덱(`slides/lecture13_stationary_simulation_warmup.pptx`)에
인용한 모든 실행값이 여기서 재현·보존된다.

## 빠른 시작

```bash
cd lectures/lecture13
python3 run_sample.py            # 보존된 results/ 스냅샷 재검증 (덱의 값)
python3 run_sample.py --rerun    # 재실행 — sim 값이 달라진다 (핵심 관찰)
python3 run_sample.py --list     # 모델/기준값 목록만
```

동봉 Mercury 6.2 JAR과 Java 8을 자동 탐지한다.
공통 실행기는 `lectures/common/run_mercury.py`.

## 모델

| 파일 | 내용 |
|---|---|
| `models/stsim_w0.mry` | Up(0)↔Down(1) 순환(Fail 100h, Repair 10h)·**고장 상태 시작**. exact(수치해석)와 sim(시뮬레이션)을 한 행에 출력. warmup=0 |
| `models/stsim_w50.mry` | 같은 모델, warmup=50 |
| `models/stsim_w5000.mry` | 같은 모델, warmup=5000 |

```
SPN Single {
  place Up(tokens=0);  place Down(tokens=1);
  timedTransition Fail(inputs=[Up], outputs=[Down], delay=100);
  timedTransition Repair(inputs=[Down], outputs=[Up], delay=10);
  metric exact = stationaryAnalysis(method="direct", expression="P{#Up=1}");
  metric sim = stationarySimulation(parameters=(warmup=0,confidenceLevel=0.95,
      maxRelativeError=0.005,minFiringTransitions=100,maxTimeMilliseconds=60000),
      expression="P{#Up=1}");
}
```

세 파일의 차이는 `warmup=` 숫자 하나뿐이다(한 줄 diff 실험).

## 기준값 대조표 (results/ 스냅샷, 2026-11-08 실행)

| 모델 | exact (수치해석) | sim (시뮬레이션) | 차이 sim−exact |
|---|---:|---:|---:|
| stsim_w0 | 0.9090909140169128 | 0.9065749618849296 | −0.002516 |
| stsim_w50 | 0.9090909140169128 | 0.9047238887031998 | −0.004367 |
| stsim_w5000 | 0.9090909140169128 | 0.9081481914714574 | −0.000943 |

- exact = 10/11 = 0.909091 (π(Up)=μ/(λ+μ), 7회차 유도) — 결정론적, 재실행 불변.
- sim은 random seed 때문에 **실행마다 달라진다**. 위 값은 한 번의 실행
  스냅샷이며, 표·덱에 시점을 명시한다. `--rerun`으로 직접 확인할 수 있다.
- 세 차이 모두 종료조건 허용 오차(0.005×0.909091≈±0.0045) 안. Down=1 시작의
  편향 방향(아래)은 15장 가설과 일치, w50의 큰 차이는 단일 실행 잡음의 예시.
- 과도 시정수 1/(λ+μ)=9.09h — warmup 50h≈5.5τ, 5000h≈550τ.

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture13_stationary_simulation_warmup.pptx
```

공통 레이아웃 라이브러리는 `lectures/common/deck_lib.py`, Mercury 화면은
`lectures/common/figs/`. 덱은 총 50장 — 구성은 A 도입(1–5) /
B 시간비율 시뮬레이션·워밍업·종료조건(6–10) / C 실험 설계·정확해 유도(11–19) /
D .mry 문법·실행 방법(20–29) / E 실행·해부·재실행 관찰(30–41) /
F 12회차 대비·확장(42–47) / G·H 마무리(48–50). (덱의 섹션 표기는
D=설계, F=실행과 결과, G=비교·확장, H=마무리 라벨 사용)

## 비고

- `results/`는 실제 실행 원본. 기본 실행 모드는 스냅샷을 보존·재검증하며,
  `--rerun`이나 강사 시연에서 새 값이 나와도 스냅샷 파일이 덮여야 덱 값과
  달라진다 — 실행 시각 기록 관례(덱 40장)를 따른다.
- Mercury CLI의 `transientSimulation`은 이 패키지에서 사용하지 않는다(12회차
  README 참조). `stationarySimulation`은 .mry 문법으로 조건이 명시적이고
  exact와 같은 파일에서 대조되므로 이 회차에서 다룬다.
- 시뮬레이션 보고 형식 — 값 + (시작 상태, warmup, 종료조건, 실행 시각)을
  함께 기록한다.
