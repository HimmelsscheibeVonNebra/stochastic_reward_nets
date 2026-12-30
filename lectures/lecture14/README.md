# 14회차 샘플 패키지 — 평균이 같은 지수·Erlang 수리

이론 교안: [THEORY.md](THEORY.md)

14회차 실습 "평균이 같은 지수·Erlang 수리"의 모델·실행기·기록을 하나로 묶은
패키지. 슬라이드 덱(`slides/lecture14_exp_vs_erlang.pptx`)에 인용한 모든
실행값이 여기서 재현된다.

## 빠른 시작

```bash
cd lectures/lecture14
python3 run_sample.py            # 2개 모델 × 4시점 실행 + 검산식 자동 대조
python3 run_sample.py --list     # 모델/기준값 목록만
```

동봉 Mercury 6.2 JAR과 Java 8을 자동 탐지한다.
공통 실행기는 `lectures/common/run_mercury.py`.

## 모델

| 파일 | 내용 |
|---|---|
| `models/exp_repair.mry` | Down(1)→R(지수 10h)→Done. 완료 CDF P{#Done=1}=1−e^(−t/10) |
| `models/erlang2_repair.mry` | Down(1)→S1(5h)→Mid→S2(5h)→Done. CDF=1−e^(−t/5)(1+t/5) |

```
SPN Erl2 {
  place Down(tokens=1);  place Mid(tokens=0);  place Done(tokens=0);
  timedTransition S1(inputs=[Down], outputs=[Mid], delay=5);
  timedTransition S2(inputs=[Mid], outputs=[Done], delay=5);
  metric cdf = transientAnalysis(time=evalTime, expression="P{#Done=1}");
  ...
}
```

두 모델 모두 고장 상태(Down=1)에서 시작해 수리 완료 후 정지(Done 흡수).
평균은 둘 다 10h, 시점도 5·10·20·40h로 동일 — 다른 것은 중간 구조(Mid와
단계 분해)뿐이다.

## 기준값 대조표 (run_sample.py가 자동 검증)

| 기한 S | 지수 1−e^(−S/10) | Erlang-2 1−e^(−S/5)(1+S/5) | 실측(지수) | 실측(Erlang) | 우세 |
|---:|---:|---:|---:|---:|---|
| 5 h | 0.393469 | 0.264241 | 0.393469307 | 0.264241094 | 지수 |
| 10 h | 0.632121 | 0.593994 | 0.632120531 | 0.593994153 | 지수 |
| 20 h | 0.864665 | 0.908422 | 0.864664732 | 0.908421866 | **Erlang** |
| 40 h | 0.981684 | 0.996981 | 0.981684404 | 0.996980915 | Erlang |

8개 값 전부 손계산과 소수 6자리 일치. **크기 역전**이 이 회차의 핵심 관찰이며
교차점은 t*≈12.56h(평균 10h의 약 1.25배, 12h에서는 지수 우세·13h에서는
Erlang 우세). SLA 기한 설계에 따라 선택이 달라진다 — S=10h이면 지수,
S=20h이면 Erlang.

변동성: 지수 σ=10(CV=1), Erlang-2 σ=√50≈7.07(CV=1/√2≈0.707).
Erlang-k 일반화는 CV=1/√k — k→∞에서 상수 10h로 수렴.

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture14_exp_vs_erlang.pptx
```

공통 레이아웃 라이브러리는 `lectures/common/deck_lib.py`, Mercury 화면은
`lectures/common/figs/`. 덱은 총 50장 — 구성은 A 도입(1–5) /
B 같은 평균·CV·교차점 개념(6–10) / C 두 모델·CDF 검산(11–19) /
D .mry 전문·실행 준비(20–29) / E 실행·역전 관찰·차트(30–41) /
F SLA 비교·실측 CV·확장(42–47) / G·H 마무리(48–50). (덱의 섹션 표기는
D=설계, F=실행과 결과, G=비교·확장, H=마무리 라벨 사용)

## 비고

- 결과 파일 `results/`는 실제 실행 원본(stdout/stderr, execution.json).
- 33장 차트의 곡선은 닫힌식(0.5h 간격 계산), 점 8개는 results/ 실측값.
- 실제 수리데이터의 CV는 1보다 훨씬 작다(연구 노트 `src/srn_model/mercury/RESULTS.md`
  의 실측 복구시간 표 — 예: 평균 0.29·std 0.02~0.05). 지수 가정은
  '무기억 + CV=1' 가정이라는 2회차 약속의 회수가 이 회차의 숙제다.
- 두 분포 비교 보고 관례 — 평균·CV·교차점·기한별 우열 표의 넷을 함께 기록.
