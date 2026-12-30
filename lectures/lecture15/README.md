# 15회차 샘플 패키지 — 유한 용량 대기열

이론 교안: [THEORY.md](THEORY.md)

15회차 실습 "유한 용량 대기열"의 모델·실행기·기록을 하나로 묶은 패키지.
슬라이드 덱(`slides/lecture15_finite_capacity_queue.pptx`)에 인용한 모든
실제 실행값이 여기서 재현된다.

## 빠른 시작

```bash
cd lectures/lecture15
python3 run_sample.py            # mm11·mm12 실행 + 기준값 자동 대조
python3 run_sample.py --list     # 모델/기준값 목록만
```

동봉 Mercury 6.2 JAR과 Java 8(Linux `java8-linux/` 또는 macOS 번들)을 자동
탐지한다. 위치가 다르면 `MERCURY_JAVA=/path/to/java8/bin/java python3 run_sample.py`.
공통 실행기는 `lectures/common/run_mercury.py`.

## 모델

매뉴얼 Figure 334의 M/M/1/K 패턴 그대로 — 도착률 λ=0.8/h(delay 1.25h),
서비스율 μ=1/h(delay 1h). 용량 k는 `free` place의 초기 토큰 수이고,
만원(#free=0)에서의 도착은 즉시 전이 `loss`로 사라진다(억제 arc `free ⇢ loss`).

| 파일 | 내용 |
|---|---|
| `models/mm11.mry` | M/M/1/1 (k=1) — 만원·평균·가동 3지표 |
| `models/mm12.mry` | M/M/1/2 (k=2) — 15회차 기준 모델 (덱 26·27장 diff) |

```
SPN MM12 {
  place buffer;  place free(tokens=2);  place generated;
  immediateTransition enter(inputs=[generated,free], outputs=[buffer]);
  immediateTransition loss(inputs=[generated], inhibitors=[free]);
  timedTransition generate(outputs=[generated], delay=1.25);
  timedTransition service(inputs=[buffer], outputs=[free], delay=1);
  metric full = stationaryAnalysis(method="direct", expression="P{#buffer=2}");
  ...
}
```

## 기준값 대조표 (run_sample.py가 자동 검증)

| 검증 항목 | 해석 기준값 | 실제 실행값 | 오차 |
|---|---:|---:|---:|
| M/M/1/1 차단확률 ρ/(1+ρ) | 0.444444 | 0.4444444444444444 | 0 |
| M/M/1/1 평균 고객 | 0.444444 | 0.4444444444444444 | 0 |
| M/M/1/2 만원 확률 0.262295 | 0.262295 | 0.26229506351396237 | 1.8e-8 |
| M/M/1/2 평균 고객 0.852459 | 0.852459 | 0.8524589876883859 | 2.9e-8 |
| M/M/1/2 가동률 → 처리율 0.590164 | 0.590164 | 0.5901639241744235 | 1.0e-8 |

π 비율 — M/M/1/1: (1 : 0.8)/1.8, M/M/1/2: (1 : 0.8 : 0.64)/2.44.
처리율 검산: μ·busy = λ(1−π_k) = 1×0.590164 = 0.8×0.737705 = 0.590164/h.
10⁻⁸ 수준의 잔차는 direct(GTH) 수치해석 오차(해석 정밀도 10⁻⁷ 이내).

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture15_finite_capacity_queue.pptx
```

공통 레이브러리는 `lectures/common/deck_lib.py`(범용 PN `pn_model`,
`ctmc_chain`, `steps_calc`, `def_card` 등). Mercury 화면은
`lectures/common/figs/`(공식 매뉴얼 추출 Figure). 덱은 총 50장 —
구성은 A 도입(1–5) / B 핵심 개념·용량·차단·처리율(6–10) /
C π 손계산(11–19) / D 설계·Mercury(20–31) / E 실행·결과(32–41) /
F 비교·확장 k 스윕 예고·M/M/1(42–47) / G 마무리(48–50).

## 비고

- 결과 파일 `results/`는 실제 실행 원본(stdout/stderr, execution.json).
- k를 바꾸는 실험(k=1/2/3, 서비스 2배, free=0 오류)은 16회차 패키지가
  이어받는다(`lectures/lecture16`). 최종 용량 선택은 18회차.
- delay는 평균시간(h), rate는 그 역수(h⁻¹). 용량 k는 '서비스 중인 고객
  포함 시스템 내 최대 인원' — free 초기 토큰으로 표현한다.
