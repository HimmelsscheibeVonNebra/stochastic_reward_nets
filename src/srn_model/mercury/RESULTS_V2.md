# 모델 v2 실행 결과 및 실측 비교 (probe + address-failover 위상 분리, CF1 단독 보정)

실측 소스: `data/srn_3090_e7/summary/E7_combined_summary.csv` (E5v2/cache_only/registry_only = baseline 컨트롤러, E8 = domain-aware 컨트롤러), 위상 평균: `data/srn_3090_e7/summary/phase_breakdown.csv` (`src/server/build_e7_summary.py`가 raw JSON에서 생성).
v1(`run_mercury.py`, `results/`)은 변경하지 않았다. v2는 `run_mercury_v2.py`가 `results_v2/`에 생성한다. 이 비교는 저장된 측정 파일만 읽으며 물리 노드를 다시 실행하지 않는다.

## 1. net 구조 변경

- v1: `control →t_c→ decision → (routing) → … → running →t_h→ ready`. 단일 제어 위상 t_c(8.619935 s)는 옛 E2 P3 총복구시간에서 start·health를 뺀 잔차였다.
- v2: `control →t_c(probe)→ decision → (routing 동일) → … → running →t_h→ healthy(P_W) →t_v(address failover)→ ready(P_H)`. routing·자원·inhibitor·우선순위·pull·start·health 전이는 `run_mercury.net()`을 그대로 호출해 재사용하므로 v1과 동일하다.
- 새 place `healthy`=P_W(컨테이너는 건강하지만 서비스 주소가 아직 옮겨지지 않음), 새 timed 전이 `failoverDone`=t_v. 흡수 상태는 여전히 `ready`, `blocked`뿐이다. 성공 경로는 모두 P_W와 t_v를 지난다(단위 테스트 `test_model_v2.py`).
- 보상은 v1과 같다: 에피소드 I-COA = (1/S)∫₀^S F_Z(t)dt, S=30 s, F_Z = `ready` 도달 CDF.

## 2. 보정 프로토콜 (CF1 셀만 사용, out-of-sample 예측)

각 컨트롤러의 모든 timed 평균은 그 컨트롤러의 **CF1 셀(P2–P5, 셀당 10 trial)** 위상 평균만으로 정한다. 단, baseline P3의 비단조 감지 기록 1회는 detect/probe에서만 제외하여 이 두 평균은 9회 기준이다. t_v = CF1 failover 평균, t_c = CF1 probe 평균, t_s = CF1 start 평균, t_h = CF1 health 평균(4셀 비가중 평균), t_p = CF1에서 pull이 발생한 P2·P4 두 셀의 pull 평균, t_m = t_p (b = 1). CF3/CF5/S14/S15/S16/S156은 이 값으로 **예측**한다(재적합 없음). 실측 detect 구간(장애 주입→감지, CF1 평균 baseline 0.382 s / domain-aware 0.372 s)은 모델 위상에 포함하지 않았다(아래 표의 참고열).

### baseline 컨트롤러 CF1 셀 (`phase_breakdown.csv`, 단위 s)

| CF1 셀 | detect(미모델) | probe → t_c | pull → t_p | start → t_s | health → t_h | failover → t_v |
|---|---:|---:|---:|---:|---:|---:|
| P2 CF1 | 0.374 | 1.292 | 8.653 | 0.491 | 0.117 | 10.102 |
| P3 CF1 | 0.379 | 6.404 | (0.000, cached: 제외) | 0.355 | 0.114 | 10.101 |
| P4 CF1 | 0.391 | 1.852 | 8.192 | 0.487 | 0.117 | 10.102 |
| P5 CF1 | 0.382 | 1.684 | (0.000, cached: 제외) | 0.421 | 0.117 | 10.108 |
| **모델 평균** | (0.3815) | **2.8080** | **8.4225** (P2,P4) | **0.4385** | **0.1163** | **10.1033** |

경로별 평균 복구시간(모델, detect 제외): cached 13.466 s, pull 21.889 s (primary·mirror 동일, b=1). CTMC rate = 1/평균.

### domain-aware 컨트롤러 CF1 셀 (`phase_breakdown.csv`, 단위 s)

| CF1 셀 | detect(미모델) | probe → t_c | pull → t_p | start → t_s | health → t_h | failover → t_v |
|---|---:|---:|---:|---:|---:|---:|
| P2 CF1 | 0.382 | 3.515 | 9.202 | 1.057 | 0.117 | 2.457 |
| P3 CF1 | 0.366 | 1.327 | (0.000, cached: 제외) | 0.288 | 0.117 | 2.084 |
| P4 CF1 | 0.367 | 1.284 | 8.674 | 0.467 | 0.117 | 2.083 |
| P5 CF1 | 0.375 | 1.341 | (0.000, cached: 제외) | 0.290 | 0.118 | 2.082 |
| **모델 평균** | (0.3725) | **1.8668** | **8.9380** (P2,P4) | **0.5255** | **0.1173** | **2.1765** |

경로별 평균 복구시간(모델, detect 제외): cached 4.686 s, pull 13.624 s (primary·mirror 동일, b=1). CTMC rate = 1/평균.

### 진단용 "per-CF probe" 변형 (out-of-sample 아님)

예측 대상 시나리오의 실측 셀에서 probe 평균을 가져와 t_c만 바꾼 변형이다. probe 외의 위상은 CF1 보정값 그대로다. 중첩 CF3/CF5는 `phase_breakdown.csv`의 해당 CF 행(복구된 정책만) 평균, S14/S15/S16/S156은 raw JSON(`E7_cache_loss_only`, `E7_registry_loss_only`, `E7_mirror_loss_only`, `E7_both_registries_loss`)에서 같은 정의(T_recovery_started − T_failure_detected, restored trial)로 계산한 정책별 평균의 평균이다. 감지 시각이 injection–recovery_started 구간 밖이면 detect/probe 평균에서만 제외한다. Baseline CF1 P3와 domain-aware CF3 P2는 각각 10회 중 1회가 제외되어 9회이다. Figure 9는 별도 e8_phase_breakdown.csv에서 감지+probe+dispatch를 묶어 모든 복구 trial을 사용한다.

| 컨트롤러 | 시나리오 | probe 평균 t_c (s) | 사용 셀 | 셀별 probe |
|---|---|---:|---:|---|
| baseline | CF1 (보정값) | 2.8080 | 4 | P2 1.292, P3 6.404, P4 1.852, P5 1.684 |
| baseline | CF3 | 3.6612 | 4 | P2 2.740, P3 6.004, P4 2.731, P5 3.170 |
| baseline | CF5 | 5.6460 | 2 | P4 5.615, P5 5.677 |
| baseline | S14 | 1.9996 | 3 | P2 1.267, P4 2.331, P5 2.400 |
| baseline | S15 | 6.7015 | 3 | P3 6.718, P4 6.681, P5 6.705 |
| baseline | S16 | 5.5444 | 4 | P2 3.882, P3 6.100, P4 6.092, P5 6.104 |
| baseline | S156 | 9.3857 | 2 | P3 9.379, P5 9.393 |
| domain-aware | CF1 (보정값) | 1.8668 | 4 | P2 3.515, P3 1.327, P4 1.284, P5 1.341 |
| domain-aware | CF3 | 2.7550 | 4 | P2 2.752, P3 2.783, P4 2.723, P5 2.762 |
| domain-aware | CF5 | 2.2620 | 2 | P4 2.119, P5 2.405 |

## 3. MAE 표 (Model − 실측, 절대오차 평균)

| 셀 그룹 | n | v1 | v2 CF1 보정 | v2 per-CF probe (진단) |
|---|---:|---:|---:|---:|
| baseline CF1 (in-sample, 4셀) | 4 | 0.161693 | 0.071058 | 0.071058 |
| (a) baseline 중첩 CF3/CF5 (out-of-sample, 8셀) | 8 | 0.202282 | 0.141582 | 0.115232 |
| (b) baseline 분해 S14/S15/S16/S156 (out-of-sample, 16셀) | 16 | 0.214776 | 0.146800 | 0.094688 |
| domain-aware CF1 (in-sample, 4셀) | 4 | 0.124307 | 0.039325 | 0.039325 |
| (c) domain-aware CF3 (out-of-sample, 4셀) | 4 | 0.063732 | 0.082325 | 0.054061 |
| (d) domain-aware CF5 P4/P5 (out-of-sample, 2셀, 재측정 N=30) | 2 | 0.046210 | 0.098298 | 0.086229 |
| domain-aware CF5 P2/P3 (경로 없음, 정보용) | 2 | 0.000000 | 0.000000 | 0.000000 |
| baseline out-of-sample 합계 (a)+(b) | 24 | 0.210611 | 0.145061 | 0.101536 |
| 전체 out-of-sample (a)+(b)+(c)+(d) | 30 | 0.180067 | 0.133579 | 0.094186 |

domain-aware CF5 P4/P5는 재측정(`E8_domain_aware_cf5redo`, 셀당 30 trial) 값을 사용했으며 (d)로 MAE에 포함했다. baseline 중첩 CF3/CF5 (a)는 E5v2 표(셀당 10 trial)와 비교한다; 참고로 baseline CF5 생존 정책을 N=30으로 합친 `E5v2_cf5_n30` 표(P4 0.106, P5 0.082)는 E5v2 값(P4 0.078, P5 0.076)과 0.03 이내다.

### 셀 그룹별 부호 오차 (Model − 실측)

| 셀 그룹 | v1 평균 부호오차 | v2 CF1 보정 평균 부호오차 | v2 per-CF 평균 부호오차 |
|---|---:|---:|---:|
| baseline CF1 (in-sample, 4셀) | +0.161693 | +0.071058 | +0.071058 |
| (a) baseline 중첩 CF3/CF5 (out-of-sample, 8셀) | +0.202282 | +0.141582 | +0.115232 |
| (b) baseline 분해 S14/S15/S16/S156 (out-of-sample, 16셀) | +0.214776 | +0.146800 | +0.094688 |
| domain-aware CF1 (in-sample, 4셀) | -0.124307 | +0.021750 | +0.021750 |
| (c) domain-aware CF3 (out-of-sample, 4셀) | -0.063732 | +0.082325 | +0.054061 |
| (d) domain-aware CF5 P4/P5 (out-of-sample, 2셀, 재측정 N=30) | -0.046210 | +0.098298 | +0.086229 |
| domain-aware CF5 P2/P3 (경로 없음, 정보용) | +0.000000 | +0.000000 | +0.000000 |

## 4. 셀별 비교

| 컨트롤러 | 정책 | 시나리오 | 장애 노드 | 모델 경로 | 실측 경로 | v1 | v2 CF1보정 | v2 per-CF | 실측 평균 | 실측 std | 복구/시행 | 오차 v1 | 오차 v2 CF1보정 | 오차 v2 per-CF | v2 평균복구(s) | 실측 평균복구(s) | 비고 |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| baseline | P2 | CF1 | VM1 | pull_primary | primary@VM2 | 0.420040 | 0.358513 | 0.358513 | 0.299000 | 0.0369 | 10/10 | +0.121040 | +0.059513 | +0.059513 | 21.889 | 21.029 | in-sample |
| baseline | P3 | CF1 | VM1 | cached | local@VM2 | 0.696197 | 0.576454 | 0.576454 | 0.415200 | 0.1384 | 10/10 | +0.280997 | +0.161254 | +0.161254 | 13.466 | 17.545 | in-sample |
| baseline | P4 | CF1 | VM1 | pull_primary | primary@VM2 | 0.420040 | 0.358513 | 0.358513 | 0.295300 | 0.0502 | 10/10 | +0.124740 | +0.063213 | +0.063213 | 21.889 | 21.141 | in-sample |
| baseline | P5 | CF1 | VM1 | cached | local@VM2 | 0.696197 | 0.576454 | 0.576454 | 0.576200 | 0.0439 | 10/10 | +0.119997 | +0.000254 | +0.000254 | 13.466 | 12.713 | in-sample |
| baseline | P2 | CF3 | VM1,VM2,VM3 | pull_primary | primary@VM4 | 0.420040 | 0.358513 | 0.338765 | 0.202300 | 0.0092 | 10/10 | +0.217740 | +0.156213 | +0.136465 | 21.889 | 23.930 |  |
| baseline | P3 | CF3 | VM1,VM2,VM3 | cached | local@VM4 | 0.696197 | 0.576454 | 0.551345 | 0.404400 | 0.1118 | 10/10 | +0.291797 | +0.172054 | +0.146945 | 13.466 | 17.867 |  |
| baseline | P4 | CF3 | VM1,VM2,VM3 | pull_primary | primary@VM4 | 0.420040 | 0.358513 | 0.338765 | 0.203200 | 0.0092 | 10/10 | +0.216840 | +0.155313 | +0.135565 | 21.889 | 23.904 |  |
| baseline | P5 | CF3 | VM1,VM2,VM3 | cached | local@VM4 | 0.696197 | 0.576454 | 0.551345 | 0.490900 | 0.0127 | 10/10 | +0.205297 | +0.085554 | +0.060445 | 13.466 | 15.271 |  |
| baseline | P2 | CF5 | VM1,VM2,VM3,VM4,VM5 | none | none | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.0000 | 0/10 | +0.000000 | +0.000000 | +0.000000 | — | — |  |
| baseline | P3 | CF5 | VM1,VM2,VM3,VM4,VM5 | none | none | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.0000 | 0/10 | +0.000000 | +0.000000 | +0.000000 | — | — |  |
| baseline | P4 | CF5 | VM1,VM2,VM3,VM4,VM5 | pull_mirror | mirror@VM6 | 0.420040 | 0.358513 | 0.297969 | 0.077600 | 0.0083 | 10/10 | +0.342440 | +0.280913 | +0.220369 | 21.889 | 27.672 |  |
| baseline | P5 | CF5 | VM1,VM2,VM3,VM4,VM5 | pull_mirror | mirror@VM6 | 0.420040 | 0.358513 | 0.297969 | 0.075900 | 0.0086 | 10/10 | +0.344140 | +0.282613 | +0.222069 | 21.889 | 27.722 |  |
| baseline | P2 | S14 | VM1,VM2,VM3,VM4 | pull_primary | primary@VM6 | 0.420040 | 0.358513 | 0.378341 | 0.290500 | 0.0241 | 10/10 | +0.129540 | +0.068013 | +0.087841 | 21.889 | 21.285 |  |
| baseline | P3 | S14 | VM1,VM2,VM3,VM4 | none | none | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.0000 | 0/10 | +0.000000 | +0.000000 | +0.000000 | — | — |  |
| baseline | P4 | S14 | VM1,VM2,VM3,VM4 | pull_primary | primary@VM6 | 0.420040 | 0.358513 | 0.378341 | 0.230400 | 0.0064 | 10/10 | +0.189640 | +0.128113 | +0.147941 | 21.889 | 23.089 |  |
| baseline | P5 | S14 | VM1,VM2,VM3,VM4 | pull_primary | mirror@VM6 | 0.420040 | 0.358513 | 0.378341 | 0.205000 | 0.0037 | 10/10 | +0.215040 | +0.153513 | +0.173341 | 21.889 | 23.850 |  |
| baseline | P2 | S15 | VM1,VM5 | none | none | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.0000 | 0/10 | +0.000000 | +0.000000 | +0.000000 | — | — |  |
| baseline | P3 | S15 | VM1,VM5 | cached | local@VM2 | 0.696197 | 0.576454 | 0.470204 | 0.381500 | 0.0008 | 10/10 | +0.314697 | +0.194954 | +0.088704 | 13.466 | 18.555 |  |
| baseline | P4 | S15 | VM1,VM5 | pull_mirror | mirror@VM2 | 0.420040 | 0.358513 | 0.279188 | 0.079500 | 0.0041 | 10/10 | +0.340540 | +0.279013 | +0.199688 | 21.889 | 27.616 |  |
| baseline | P5 | S15 | VM1,VM5 | cached | local@VM2 | 0.696197 | 0.576454 | 0.470204 | 0.381300 | 0.0011 | 10/10 | +0.314897 | +0.195154 | +0.088904 | 13.466 | 18.561 |  |
| baseline | P2 | S16 | VM1,VM6 | pull_primary | primary@VM2 | 0.420040 | 0.358513 | 0.299881 | 0.207700 | 0.0370 | 10/10 | +0.212340 | +0.150813 | +0.092181 | 21.889 | 23.770 |  |
| baseline | P3 | S16 | VM1,VM6 | cached | local@VM2 | 0.696197 | 0.576454 | 0.499326 | 0.402100 | 0.0007 | 10/10 | +0.294097 | +0.174354 | +0.097226 | 13.466 | 17.936 |  |
| baseline | P4 | S16 | VM1,VM6 | pull_primary | primary@VM2 | 0.420040 | 0.358513 | 0.299881 | 0.096700 | 0.0038 | 10/10 | +0.323340 | +0.261813 | +0.203181 | 21.889 | 27.100 |  |
| baseline | P5 | S16 | VM1,VM6 | cached | local@VM2 | 0.696197 | 0.576454 | 0.499326 | 0.402100 | 0.0005 | 10/10 | +0.294097 | +0.174354 | +0.097226 | 13.466 | 17.938 |  |
| baseline | P2 | S156 | VM1,VM5,VM6 | none | none | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.0000 | 0/10 | +0.000000 | +0.000000 | +0.000000 | — | — |  |
| baseline | P3 | S156 | VM1,VM5,VM6 | cached | local@VM2 | 0.696197 | 0.576454 | 0.411491 | 0.292500 | 0.0006 | 10/10 | +0.403697 | +0.283954 | +0.118991 | 13.466 | 21.226 |  |
| baseline | P4 | S156 | VM1,VM5,VM6 | none | none | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.0000 | 0/10 | +0.000000 | +0.000000 | +0.000000 | — | — |  |
| baseline | P5 | S156 | VM1,VM5,VM6 | cached | local@VM2 | 0.696197 | 0.576454 | 0.411491 | 0.291700 | 0.0011 | 10/10 | +0.404497 | +0.284754 | +0.119791 | 13.466 | 21.250 |  |
| domain-aware | P2 | CF1 | VM1 | pull_primary | primary@VM2 | 0.420040 | 0.564548 | 0.564548 | 0.442400 | 0.0093 | 10/10 | -0.022360 | +0.122148 | +0.122148 | 13.624 | 16.729 | in-sample |
| domain-aware | P3 | CF1 | VM1 | cached | local@VM2 | 0.696197 | 0.843801 | 0.843801 | 0.860600 | 0.0349 | 10/10 | -0.164403 | -0.016799 | -0.016799 | 4.686 | 4.181 | in-sample |
| domain-aware | P4 | CF1 | VM1 | pull_primary | primary@VM2 | 0.420040 | 0.564548 | 0.564548 | 0.566900 | 0.0365 | 10/10 | -0.146860 | -0.002352 | -0.002352 | 13.624 | 12.992 | in-sample |
| domain-aware | P5 | CF1 | VM1 | cached | local@VM2 | 0.696197 | 0.843801 | 0.843801 | 0.859800 | 0.0352 | 10/10 | -0.163603 | -0.015999 | -0.015999 | 4.686 | 4.207 | in-sample |
| domain-aware | P2 | CF3 | VM1,VM2,VM3 | pull_primary | primary@VM4 | 0.420040 | 0.564548 | 0.537619 | 0.456000 | 0.0075 | 10/10 | -0.035960 | +0.108548 | +0.081619 | 13.624 | 16.320 |  |
| domain-aware | P3 | CF3 | VM1,VM2,VM3 | cached | local@VM4 | 0.696197 | 0.843801 | 0.814202 | 0.780400 | 0.0025 | 10/10 | -0.084203 | +0.063401 | +0.033802 | 4.686 | 6.588 |  |
| domain-aware | P4 | CF3 | VM1,VM2,VM3 | pull_primary | primary@VM4 | 0.420040 | 0.564548 | 0.537619 | 0.470100 | 0.0046 | 10/10 | -0.050060 | +0.094448 | +0.067519 | 13.624 | 15.896 |  |
| domain-aware | P5 | CF3 | VM1,VM2,VM3 | cached | local@VM4 | 0.696197 | 0.843801 | 0.814202 | 0.780900 | 0.0004 | 10/10 | -0.084703 | +0.062901 | +0.033302 | 4.686 | 6.574 |  |
| domain-aware | P2 | CF5 | VM1,VM2,VM3,VM4,VM5 | none | none | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.0000 | 0/10 | +0.000000 | +0.000000 | +0.000000 | — | — | 경로 없음 |
| domain-aware | P3 | CF5 | VM1,VM2,VM3,VM4,VM5 | none | none | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.0000 | 0/10 | +0.000000 | +0.000000 | +0.000000 | — | — | 경로 없음 |
| domain-aware | P4 | CF5 | VM1,VM2,VM3,VM4,VM5 | pull_mirror | mirror@VM6 | 0.420040 | 0.564548 | 0.552479 | 0.479800 | 0.0320 | 30/30 | -0.059760 | +0.084748 | +0.072679 | 13.624 | 15.605 |  |
| domain-aware | P5 | CF5 | VM1,VM2,VM3,VM4,VM5 | pull_mirror | mirror@VM6 | 0.420040 | 0.564548 | 0.552479 | 0.452700 | 0.0078 | 30/30 | -0.032660 | +0.111848 | +0.099779 | 13.624 | 16.418 |  |

## 5. 해석

- **구조 분리의 효과(baseline, out-of-sample)**: 중첩 CF3/CF5 8셀 MAE는 v1 0.202 → v2 0.142, 분해 S14/S15/S16/S156 16셀은 0.215 → 0.147이다. CF1 셀만으로 정한 위상 평균(t_c 2.81 s, t_p 8.42 s, t_v 10.10 s)으로 다른 장애 집합을 예측한 결과이며 재적합이 아니다.
- **컨트롤러 간 차이가 모델에 들어온다(v1은 불가능)**: domain-aware는 failover t_v 2.18 s(baseline 10.10 s), probe t_c 1.87 s(baseline 2.81 s)로 보정된다. 같은 셀의 실측 I-COA 차이(domain-aware − baseline)는 CF3에서 P2 +0.254, P3 +0.376, P4 +0.267, P5 +0.290이고 v2는 pull 경로 +0.206, cached 경로 +0.267로 그 부호와 크기를 재현한다; v1은 두 컨트롤러에 같은 값을 주므로 차이가 0이다. 다만 domain-aware CF3 4셀의 MAE는 v1 0.064, v2 0.082로 v2가 더 크다. v1의 이 수치는 우연한 상쇄다: 단일 모수 집합인 v1은 baseline CF3를 +0.233 과대평가하면서 domain-aware CF3를 -0.064 과소평가하고(부호 반전), v2는 두 컨트롤러 모두 같은 방향(+)의 잔차를 남긴다(domain-aware CF1 in-sample MAE 0.039 → CF3 0.082; probe가 CF1 1.87 s → CF3 2.75 s로 늘어난 몫이 대부분이며 per-CF probe 변형에서는 0.054).
- **경로 유무는 v1과 같이 모두 일치**: 실측 0/10인 8셀(P2 CF5, P3 CF5, P3 S14, P2 S15, P2 S156, P4 S156, domain-aware P2 CF5, domain-aware P3 CF5)은 모델도 0이고, 모델이 양수인 32셀은 모두 실측 복구 성공률 1.0이다. routing을 v1에서 그대로 재사용했으므로 정책 순서 반전(P3↔P2가 S14/S15에서 서로 0, P4가 S156에서 0)도 그대로 재현된다.
- **가장 큰 잔여 오차**: v2 CF1 보정에서 baseline P5 S156 (+0.285; 모델 경로 cached, 실측 local@VM2). mirror fallback 셀(P4 CF5, P5 CF5, P4 S15)의 오차는 CF5 P4 +0.281, CF5 P5 +0.283, S15 P4 +0.279로 v1(약 +0.34)보다 줄었지만 여전히 양수다. 실측 CF5 probe는 5.65 s, S15 probe는 6.70 s, S156 probe는 9.39 s로 CF1 평균 2.81 s보다 길고, 이 장애 집합 의존 probe 증가(죽은 호스트의 레지스트리 probe·주소 해제 시도)는 CF1 보정 모델에 없다.
- **probe 증가가 설명하는 몫(진단)**: 예측 셀의 실측 probe를 t_c에 넣으면 baseline out-of-sample 24셀 MAE는 0.145 → 0.102, domain-aware CF3는 0.082 → 0.054이다. 남는 최대 오차는 baseline P5 CF5 (+0.222)이다. 이 변형은 probe에 대해 out-of-sample이 아니므로 예측 정확도 주장에 쓰지 않는다.
- **잔여 편향의 방향과 원인**: baseline out-of-sample 양수 셀 18개 모두에서 v2가 실측보다 크다(평균 부호오차 +0.193). 위상 평균이 같아도 지수분포 가정은 복구시간 분산을 크게 만들고 max(0, 1−Z/S)의 볼록성 때문에 E[Y]가 1−E[Z]/S보다 커진다: 이 셀들에서 모델 E[Y]와 1−Σm/S의 차이는 0.025–0.088이다. 실측 복구시간 std는 18셀 중 17셀에서 1.2 s 미만(P3 CF3만 3.35 s, CV 0.19)으로 결정적에 가깝다. 또한 모델이 생략한 detect 구간 약 0.38 s는 I-COA로 약 0.013의 상향 편향을 만든다.
- **in-sample(CF1)도 완벽하지 않다**: baseline CF1 4셀 MAE 0.071, domain-aware CF1 0.039. 보정이 정책 평균 위상(예: baseline CF1 probe는 P3 6.40 s와 나머지 1.3–1.9 s의 평균 2.81 s)을 쓰기 때문에 정책별 I-COA 차이(특히 P3 vs P5의 cached 경로)는 재현하지 못한다. 정책별 probe를 따로 두면 맞겠지만 그만큼 자유 모수가 늘어 out-of-sample 성격이 약해진다.
- **domain-aware CF5 P4/P5 (재측정 N=30, out-of-sample)**: 모델 경로 pull_mirror(spare VM6), 실측 mirror@VM6. v2 CF1 보정 예측 0.565에 대해 P4 실측 0.480 (30/30), v1 -0.060, v2 +0.085, per-CF +0.073, P5 실측 0.453 (30/30), v1 -0.033, v2 +0.112, per-CF +0.100. MAE v1 0.046, v2 0.098, per-CF 0.086. domain-aware 컨트롤러는 CF5에서도 복구를 유지하고(baseline P4/P5 실측 I-COA 0.078/0.076), v2는 두 컨트롤러의 CF5 차이(실측 P4 +0.402, 모델 +0.206)를 같은 부호로 재현한다; v1은 두 컨트롤러에 같은 값을 준다.
- **S16/S156 (mirror 호스트 소실, 양 레지스트리 소실)**: S16 {VM1,VM6}에서는 primary pull(P2/P4)과 cached(P3/P5) 경로가 모두 남고 S156 {VM1,VM5,VM6}에서는 cached 경로만 남는다(P2/P4 = 0, 실측 0/10). 8셀 MAE v1 0.242, v2 0.166, per-CF 0.091; 최대 오차 P5 S156 (+0.285, 실측 평균복구 21.3 s vs 모델 13.5 s). S156의 cached 복구는 CF1보다 느리다(실측 probe 9.39 s, S16 5.54 s: 죽은 레지스트리 호스트에 대한 probe가 cached 경로에도 선행한다).

## 6. 솔버 구현 검증 (Mercury vs 독립 CTMC/적분/Monte Carlo, v1과 같은 허용오차)

net 수 114 = 컨트롤러 2 × 41 (CF1–CF5 × P1–P5 + S14/S15/S16/S156 × P2–P5) + 진단용 per-CF net 32. 각 net의 SLA 시각 확률을 Mercury로 직접 계산했고, 서로 다른 위상열마다 0.1 s 격자 CDF를 Simpson 적분해 행렬지수 CTMC 적분(quad)·0.2 s 격자·지수분포 Monte Carlo(200,000회)와 대조했다.

```json
{
  "cases": 114,
  "max_cdf_error": 1.831040439270737e-07,
  "max_reward_error": 5.970258643017701e-08,
  "quadrature_max_difference": 4.712555545793862e-08,
  "monte_carlo_samples_per_case": 200000,
  "all_checks_passed": true
}
```

파일: `results_v2/image_aware_v2.mry`, `nets.json`, `parameters.json`(사용한 모든 보정 수치와 입력 파일 sha256), `solver_validation.csv`(net별 Mercury/CTMC/MC), `comparison.csv`(실측 비교), `mercury_stdout.txt`, `execution.json`. 그림: `figures/model_v2_measurement.{pdf,svg,png}` (`publication_figure_v2.py`).
