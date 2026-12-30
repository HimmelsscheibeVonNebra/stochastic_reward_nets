# 16회차 샘플 패키지 — 민감도와 오류 진단

이론 교안: [THEORY.md](THEORY.md)

16회차 실습 "민감도와 오류 진단"의 모델·실행기·기록을 하나로 묶은 패키지.
슬라이드 덱(`slides/lecture16_sensitivity_diagnostics.pptx`)에 인용한 모든
실제 실행값이 여기서 재현된다.

## 빠른 시작

```bash
cd lectures/lecture16
python3 run_sample.py            # 5개 모델 실행 + 기준값 자동 대조
python3 run_sample.py --list     # 모델/기준값 목록만
```

동봉 Mercury 6.2 JAR과 Java 8을 자동 탐지한다. 공통 실행기는
`lectures/common/run_mercury.py`.

## 모델

15회차 mm12(k=2, λ=0.8/h, μ=1/h)를 기준으로 한 줄씩만 바꾼 변형 4종.
k 스윕(용량)·μ 변경(속도)·오류 주입(초기 marking 누락)의 세 실험.

| 파일 | 태그 | 내용 |
|---|---|---|
| `models/mm11.mry` | mm11 | k=1 — 15회차 기준점 재인용 |
| `models/mm12.mry` | mm12 | k=2 — 기준 모델 |
| `models/mm13.mry` | mm13 | k=3 — 용량 스윕(덱 21–22장) |
| `models/mm12_s05.mry` | mm12s05 | service delay 1→0.5 (μ'=2, ρ'=0.4) |
| `models/mm12_broken.mry` | mm0 | free tokens=0 오류 주입 — 진단 실연용 |

```
SPN MM12 {
  place buffer;  place free(tokens=2);  place generated;
  immediateTransition enter(inputs=[generated,free], outputs=[buffer]);
  immediateTransition loss(inputs=[generated], inhibitors=[free]);
  timedTransition generate(outputs=[generated], delay=1.25);
  timedTransition service(inputs=[buffer], outputs=[free], delay=1);
  ...
}
```

## 기준값 대조표 (run_sample.py가 자동 검증)

| 검증 항목 | 해석 기준값 | 실제 실행값 | 오차 |
|---|---:|---:|---:|
| 기준 k=2 만원 | 0.262295082 | 0.26229506351396237 | 1.9e-8 |
| k=3 만원 — 개선 | 0.173441734 | 0.17344169698786943 | 3.7e-8 |
| 서비스 2배 만원 — 개선 | 0.102564103 | 0.10256409378603597 | 8.8e-9 |
| k=3 처리율(=busy) | 0.661246612 | 0.6612465886524607 | 2.4e-8 |
| broken 처리율 | 0.0 | 0 (RESULT,mm0,0,0,0,0) | 0 |

표의 오차는 해석식의 값과 비교한 것이다. `run_sample.py`는 저장해 둔 실행값과의 재현성을 대조한다.

π 공식 — k=1/2/3: ρ=0.8의 비율 (1:ρ:…:ρᵏ) → 만원 0.444444 / 0.262295 /
0.173442. μ'=2: ρ'=0.4 → (1:0.4:0.16)/1.56 → 만원 0.102564, 평균 0.461538.
감도 — Δ만원: k+1이 −0.089/자리(감쇠), μ×2가 −0.160/h⁻¹.

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture16_sensitivity_diagnostics.pptx
```

덱은 총 50장 — 구성은 A 도입(1–5) / B 핵심 개념·민감도·진단 관점(6–10) /
C π 스윕 손계산·예측(11–19) / D 변형 모델 만들기·GUI(20–31) /
E 실행·결과·감도 대결·broken(32–41) / F 진단 실연·실수 카탈로그(42–47) /
G 마무리(48–50).

## 비고

- 결과 파일 `results/`는 실제 실행 원본(stdout/stderr, execution.json).
- 오류 진단 대본 — 증상(0,0,0) → 가설(3분류) → 확인(Token Game·Place
  속성) → 교정(free=2 복구)의 4단계(덱 40장 보고서 양식).
- 15회차 예측(k=3 만원 0.173442)을 이 회차 실측으로 확정한다. 최종
  용량 선택은 18회차 패키지가 다룬다.
