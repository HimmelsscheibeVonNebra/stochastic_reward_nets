# 17회차 샘플 패키지 — 종합 예제 ① 공유 수리

이론 교안: [THEORY.md](THEORY.md)

17회차 실습 "종합 예제 ① 공유 수리"의 모델·실행기·기록을 하나로 묶은
패키지. 슬라이드 덱(`slides/lecture17_capstone_shared_repair.pptx`)에 인용한
모든 실제 실행값이 여기서 재현된다.

## 빠른 시작

```bash
cd lectures/lecture17
python3 run_sample.py            # 3개 모델 실행 + 기준값·동일성 자동 대조
python3 run_sample.py --list     # 모델/기준값 목록만
```

동봉 Mercury 6.2 JAR과 Java 8을 자동 탐지한다. 공통 실행기는
`lectures/common/run_mercury.py`.

## 모델

4회차 공유 수리 net(장비 2대, Fail 100h·Repair 10h, InfiniteServer)에
보상 5개를 얹고 인력 수 r=1·2·3을 비교한다. 종합 예제 뼈대 5단
(설계 질문 → 모델·보상 → 독립 검산 → 해석 → 한계)의 첫 순회.

| 파일 | 태그 | 내용 |
|---|---|---|
| `models/shared2_r1.mry` | r1 | 인력 1 — 기준 (M/M/1//2) |
| `models/shared2_r2.mry` | r2 | 인력 2 — 두 건 동시 수리 (M/M/2//2) |
| `models/shared2_r3.mry` | r3 | 인력 3 — marking은 r2와 동일(Shared2R3R2) |

```
SPN Shared2 {
  place Up(tokens=2);  place Down(tokens=0);  place Repairman(tokens=1);
  timedTransition Fail(inputs=[Up], outputs=[Down],
    delay=100, serverType="InfiniteServer");
  timedTransition Repair(inputs=[Down,Repairman], outputs=[Up,Repairman],
    delay=10, serverType="InfiniteServer");
  metric up1 = stationaryAnalysis(method="direct", expression="P{#Up>0}");
  ...
}
```

## 기준값 대조표 (run_sample.py가 자동 검증)

| 검증 항목 | 해석 기준값 | 실제 실행값 | 오차 |
|---|---:|---:|---:|
| 인력 1 — 가용도 | 0.983607 | 0.9836065496881906 | <1e-7 |
| 인력 2 — 가용도 | 0.991736 | 0.9917355332818464 | <1e-7 |
| 인력 3 — 가용도(2와 동일) | 0.991736 | 0.9917355332818464 | <1e-7 |
| 인력 3 — 평균 작동(2와 동일) | 1.818182 | 1.8181818110167185 | <1e-7 |

π 비율 — M/M/1//2: (1 : 0.2 : 0.02)/1.22, M/M/2//2: (1 : 0.2 : 0.01)/1.21.
인력 2명이 되면 두 번째 고장의 수리율이 μ→2μ가 되어 π₀(전원고장)만
0.016393→0.008264로 절반. extra_check가 r2 vs r3의 모든 지표 동일
(차 < 1e-12)을 자동 검증한다 — 유효 인력 = min(장비 수, 인력 수).

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture17_capstone_shared_repair.pptx
```

덱은 총 50장 — 구성은 A 도입·2–9회차 총동원 지도(1–5) /
B 핵심 개념·뼈대·독립 검산(6–10) / C π 손계산·예측(11–19) /
D 모델·보상 만들기(20–31) / E 실행·결과·r3=r2 백미(32–41) /
F 비용 관점·한계·다음 질문(42–47) / G 마무리(48–50).

## 비고

- 결과 파일 `results/`는 실제 실행 원본(stdout/stderr, execution.json).
- r1·r2의 값은 4·8·9회차 결과와 같은 모델의 재실행 — 재현성 확인 겸.
- 개선량 — 가용도 +0.008129(+0.81%p), 평균 +0.014903대, 전원고장
  143.6h/년 → 72.4h/년(×8760h 파생). r=3의 추가 효과는 0.
- 다음(마지막) 회차는 18회차 종합 예제 ② 대기열 용량 선택.
