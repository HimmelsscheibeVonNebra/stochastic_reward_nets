# Mercury 6.2 기반 이미지 인지형 SRN 재설계

2026-09-12 · `mail.md`의 2026-07-22 의견 반영 · 기존 모델의 대체 설계

## 시작점과 실행 파일

- 실행 모델: [results/image_aware.mry](results/image_aware.mry)
- 원고 도식: [전체 실행 net, P5/CF5](figures/recovery_srn_full.png), [복구 흐름 projection](figures/recovery_srn.png), [CTMC](figures/recovery_ctmc.png), [실측·DES 비교](figures/model_measurement.png)
- 결과: [results/comparison.csv](results/comparison.csv), [실측 비교 요약](RESULTS.md)
- 전체 net 그림 생성기: [full_net_figure.py](full_net_figure.py) (`results/nets.json`의 arc 집합과 그린 arc 집합의 일치를 assert)
- 전체 net의 Graphviz 소스(참고용): [full_net_P5_CF5.dot](full_net_P5_CF5.dot)
- 검증: [results/validation.json](results/validation.json)
- 입력 근거: [results/parameters.json](results/parameters.json)
- Mercury 원시 출력과 실행 명령: `results/mercury_stdout.txt`, `mercury_stderr.txt`, `execution.json`

이 설계는 **특정 상관 장애가 발생한 직후의 단일 복구 에피소드**를 다루는
유한시간 stochastic reward net이다. 실패·수리의 장기 정상상태 가용성을 계산한 것이 아니다.
Mercury SPN 문법으로 모델을 입력하고 `transientAnalysis`로 ready marking의 확률을 계산한다.
즉시 전이를 제거한 CTMC를 별도의 행렬지수 계산 및 지수분포 Monte Carlo와 대조한다.

## 1. 메일 의견에 따른 변경

| 의견 | 반영 |
|---|---|
| 모든 전이가 검은 막대로 표시됨 | 선택만 검은 즉시 전이, 제어·pull·시작·health는 흰 시간 전이 |
| 빠진 arc와 timeout 전이 | 실행 파일에서 모든 입출력 arc 명시. 고정 SLA를 잘못된 지수 timeout으로 바꾸지 않고 관측시한과 보상 적분으로 정의 |
| 그림·수식 기호 불일치 | 아래 marking 매핑 표로 통일. 그림의 코드 이름과 `.mry` 이름 일치 |
| transition→transition, place→place 연결 | 실행 net과 그림의 모든 흐름 arc를 place↔transition으로 제한 |
| P1–P5 정렬 불일치 | 새 산출물 P1→P5로 고정. 기존 영문/국문 E2 표도 P1→P5 정렬 |
| 6노드 실험의 기여 강조 | 실측 비교 파일을 별도로 생성. 솔버 간 수치 일치는 실험 검증과 구분 |

메일의 예에서 MTTF=60 h이고 장애 **rate**는 1/60 h⁻¹이다.
Mercury의 `delay`에는 rate가 아닌 **평균시간**을 넣는다.
예를 들어 평균 pull=10.140445 s이면 `delay=10.140445`, CTMC rate=0.098615 s⁻¹이다.

## 2. 실패 도메인과 조건부 초기 marking

VM1=서비스 원본, VM2–4=백업, VM5=primary registry,
VM6=mirror registry와 spare compute가 함께 있는 도메인이다.
CFk는 `{VM1,...,VMk}`의 동시 장애로 정의한다. 초기 marking에 이 실패 집합을 반영한다.
여러 노드에 독립 장애 전이를 발화시키는 근사는 사용하지 않는다.
net 생성기는 자원 marking을 명시적으로 받으므로 중첩되지 않은 실패 집합도 같은 net으로 표현한다.
분해 실험용 추가 시나리오 S14 = `{VM1,VM2,VM3,VM4}`(백업 전멸, primary 생존),
S15 = `{VM1,VM5}`(primary registry 소실, 백업 생존), S16 = `{VM1,VM6}`(mirror registry와 spare가 함께 소실, primary·백업 생존),
S156 = `{VM1,VM5,VM6}`(양 레지스트리와 spare 소실, cached 백업 생존)를 P2–P5에 대해 생성한다(총 25 + 16 = 41 net).
S14/S15는 2026-10-07, S16/S156은 2026-10-08 E7 분해 실험(`data/srn_3090_e7/summary/E7_combined_summary.csv`의
`cache_only`/`registry_only`/`mirror_only`/`both_registries`)과 비교한다. 중첩 CF1/CF3/CF5의 실측도 같은 파일의 `E5v2` 행을 사용한다(2026-07-16 재실행의 "pull" trial은 no-op pull이어서 교체). 비교 결과는 [RESULTS.md](RESULTS.md), `results/measured_comparison.csv`; 레거시 파일 비교는 `compare_measurements.py --legacy`.

| 자원 place | 의미 / 수식 대응 | CF1 | CF3 | CF5 | S14 | S15 | S16 | S156 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| backups | Σ B_i, i∈{2,3,4}; 생존하며 용량이 있는 백업 | 3 | 1 | 0 | 0 | 3 | 3 | 3 |
| primary | G_p | 1 | 1 | 0 | 1 | 0 | 1 | 0 |
| mirror | G_m | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| spare | B_6 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| control | 복구 토큰의 시작 place | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

S16/S156에서 mirror와 spare가 함께 0인 것은 두 자원이 같은 VM6 장애 도메인에 있기 때문이다.
S16에서는 primary pull(P2/P4)과 cached(P3/P5) 경로가 모두 남고, S156에서는 cached 경로만 남는다(P2/P4 = 0).

기준 시나리오는 P3/P5의 백업 VM2–4가 모두 필요한 이미지를 가진 H_i=1인 조건이다.
VM6 spare의 Docker daemon은 이미지를 갖지 않으므로(H_6=0) cached-spare 경로는 없고,
spare 복구는 항상 pull(허용·도달 가능한 primary, 아니면 허용·도달 가능한 mirror)이다.
VM6 registry에 이미지가 존재하는 것과 VM6 Docker daemon의 cache hit는 구분한다.
따라서 mirror 경로는 기본적으로 primary와 같은 평균 pull 시간을 지불한다.
Mirror와 spare는 같은 VM6 장애 도메인에 속하므로 서로 독립인 두 자원으로 해석하지 않는다.
에피소드 도중 추가 장애·수리, 용량 경쟁, cache eviction은 이 조건부 모델 범위 밖이다.

## 3. 정책 선택과 보존 법칙

`control → controlDone(timed) → decision` 다음에 즉시 전이로 경로를 선택한다.
우선순위는 cached=4, primary=3, mirror=2, noPath=1이다.
가능한 경로가 있으면 가장 낮은 우선순위의 noPath가 발화하지 않는다.

| 정책 | allowCache | allowPrimary | allowMirror | 규칙 |
|---|---:|---:|---:|---|
| P1 | 0 | 0 | 0 | 원본 VM1의 node loss에서는 복구 불가 |
| P2 | 0 | 1 | 0 | 용량 있는 후보(백업 또는 spare) + 도달 가능한 primary 필요 |
| P3 | 1 | 0 | 0 | 살아남은 cached 백업 필요(spare는 H_6=0이므로 도움이 안 됨) |
| P4 | 0 | 1 | 1 | 백업 우선, 없으면 spare; primary 우선, 없으면 mirror |
| P5 | 1 | 1 | 1 | cached 백업 → primary pull → mirror pull |

후보 집합은 실제 컨트롤러(`recovery_controller.py`, `policies.py`)와 같이 **모든 정책에서
"생존하고 용량 > 0인 모든 노드"**이며, VM6 spare도 P2–P5 모두의 후보다. 정책은 아티팩트 권한만 다르다.
따라서 `primarySpare`는 `spare, primary, allowPrimary`를 읽고(우선순위 3, `backups` inhibitor),
`mirrorSpare`는 `spare, mirror, allowMirror`를 읽는다(우선순위 2, `primary`·`backups` inhibitor).
2026-10-06 이전 버전은 `primarySpare`가 `allowMirror`를 읽어 spare 배치를 mirror 권한에 결합했는데,
이는 실측 CF5의 P2 degraded 사유("no backup with capacity + reachable primary registry", 후보 VM6은 있었으나
primary 없음)와 맞지 않아 수정했다. 중첩 CF1/3/5의 P2–P5 값은 이 수정으로 바뀌지 않는다(P2 CF4만 0 → 0.42).
P1의 CF 결과를 컨테이너만 실패하고 VM1은 살아있는 E2 restart 결과에 적용하면 안 된다.

실행 모델에는 자원 read 조건을 **입력·출력 self-loop**로 구현했다. 예를 들어
`primaryBackup`은 `decision, backups, primary, allowPrimary`를 소비하고
`pullPrimary, backups, primary, allowPrimary`를 출력한다. 레지스트리 토큰은 소모되지 않는다.
Mirror 경로는 `primary` inhibitor를, spare 경로는 `backups` inhibitor를 사용한다.

복구 상태 집합 `{control, decision, pullPrimary, pullMirror, imageReady, running, ready, blocked}`의
토큰 합은 항상 1이다. 모든 자원·정책 토큰 수도 보존된다. `ready`, `blocked`는 흡수 상태다.
원고의 주 그림 `figures/recovery_srn_full.pdf`는 P5/CF5 인스턴스의 **전체 실행 net**이다.
15개 place, 11개 transition, 모든 입력·출력 arc(자원 read self-loop 포함)와 inhibitor arc를
`results/nets.json`에서 읽어 그리고, 그린 arc 집합이 실행 net의 arc 집합과 같음을 assert한다.
`figures/recovery_srn.pdf`는 보조용 복구 흐름 projection이다.

## 4. 시간 전이와 보정 근거

| 전이 | 평균시간(s) | 근거 |
|---|---:|---|
| controlDone | 8.619935 + a(k−1) | E2 P3 평균 총복구시간 − container_start − health |
| pullPrimaryDone | 10.140445 (large) | 기존 E1 이미지별 mean_pull_time_s |
| pullMirrorDone | 10.140445 × b | b=1 기준 시나리오; 미러 전송률 실측 보정값은 아님 |
| startDone | 0.672514 | E2 P3 container_start_time_mean |
| healthDone | 0.113423 | E2 P3 health_check_time_mean |

`a=0 s`, `b=1`이 기본값이다. 제어 잔차는 detection/policy의 독립 실측값이 아니며
오차가 포함될 수 있는 집계 근사다. extraction은 신뢰할 독립 측정값이 없어 추가하지 않는다.
각 단계가 독립 지수분포라는 것은 **모델 가정**이고 데이터로 적합성을 입증한 사실이 아니다.
기존 데이터의 작은 CV를 재현하려면 이후 Erlang/Coxian 위상 또는 일반분포 시뮬레이션과 비교해야 한다.

기존 `srn_image_aware.py`는 mirror pull=0.30 s, 시작 단계 생략 등의 가정이 있고,
기존 `des_rerun.py`는 full pull, a=1.5 s, 로그정규분포를 쓴다.
따라서 두 프로그램을 동일한 지수 위상 모델의 독립 해법이라고 설명하면 안 된다.
이 파일들은 과거 결과 재현용으로 보존하고, 새 결과는 별도 폴더에 기록한다.

## 5. CTMC와 I-COA

성공 가능한 경로에서 transient generator T는 단계별 `T[j,j]=−1/m_j`,
`T[j,j+1]=1/m_j`이고 마지막 단계에서 ready로 흡수한다.
초기분포 α는 첫 제어 단계에 확률 1이다. 즉시 정책 선택은 시간이 0인 경로 분기다.

- F(t) = Pr{M(ready,t)=1} = 1 − α exp(Tt) 1 (경로가 없으면 F(t)=0).
- 에피소드 보상 Y = 1{건강한 서비스로 복구} max(0,1−Z/S), S=30 s.
- E[Y] = (1/S) ∫₀ˢ F(t) dt.
- SLA 내 복구 확률 = F(S), SLA 미충족 확률 = 1−F(S).

고정시간 S는 CTMC의 지수분포 전이가 아니다. `delay=S`인 timeout은 평균이 S인
무작위 deadline을 만들므로 여기서는 사용하지 않는다. blocked와 시간초과도 구분한다:
blocked는 자원 경로가 없는 상태이고, 시간초과는 S에서 아직 ready가 아닌 사건이다.
복구가 S 이후에 끝나더라도 보상은 0이다. 강제중단을 모델링하려면 별도의 deadline 의미가 필요하다.

단일 서비스가 요구 용량을 모두 제공하면 A_cap=1이며 6개 도메인 중 몇 개가 살아있는지로
나눈 1/6 또는 5/6이 아니다. 건강한 복구 완료 시 H_svc=1, 실제 획득한 image gate=1이다.
p_SLA|miss(캐시 미적중 경로의 전체 복구 SLA 성공 확률)를 E[Y]에 또 곱하면 같은 SLA 성공확률을 이중으로 반영한다.
이 E[Y]는 trial 평균과 비교하는 값이며 정상상태 time-average availability의 추정값은 아니다.

## 6. 재실행

저장소 루트에서:

```bash
python3 src/srn_model/mercury/prepare_tools.py
python3 -m venv src/srn_model/mercury/.venv
src/srn_model/mercury/.venv/bin/pip install -r src/srn_model/mercury/requirements.txt
src/srn_model/mercury/.venv/bin/python src/srn_model/mercury/run_mercury.py
src/srn_model/mercury/.venv/bin/python src/srn_model/mercury/draw_model.py
src/srn_model/mercury/.venv/bin/python src/srn_model/mercury/des_validate.py
src/srn_model/mercury/.venv/bin/python src/srn_model/mercury/compare_measurements.py
src/srn_model/mercury/.venv/bin/python src/srn_model/mercury/publication_figures.py
src/srn_model/mercury/.venv/bin/python src/srn_model/mercury/full_net_figure.py
src/srn_model/mercury/.venv/bin/python -m unittest discover -s src/srn_model/mercury -p test_model.py -v
```

`comparison.csv`의 `scenario` 열이 CF1–CF5, S14, S15, S16, S156을 구분하고 `failed_nodes` 열이 실패 집합을 명시한다.
Mercury 출력 `RESULT,` 행은 net 이름(`P2S14` 등)으로 식별한다.

제공 ZIP에서 추출한 JAR는 `src/srn_model/tools/extracted/environment/Mercury6.2.jar`에 있다.
Java 26에서는 `sun/misc/BASE64Encoder` 오류가 나므로 이 프로젝트 내부 Java 8을 사용한다.
다른 환경은 `--java /path/to/java8/bin/java --jar /path/to/Mercury6.2.jar`로 지정한다.
프로젝트에 내려받은 Java 8은 [Azul 공식 배포](https://cdn.azul.com/zulu/bin/)의
`zulu8.96.0.19-ca-jdk8.0.502-macosx_aarch64.zip`이며 시스템 Java 설정은 변경하지 않았다.
Mercury 시작 시 네트워크 연결 지연을 제한하는 Java timeout 옵션을 사용한다.
Mercury의 SPN 과도해석 구현은 내부 시각 간격 0.1을 사용하므로 임의 시각의
Gauss 적분 요청은 사용하지 않는다. 0.1초 격자의 CDF를 Simpson 적분하며,
0.2초 격자와 비교해 적분 수렴을 확인한다. 같은 위상 평균을 가진 경로는 CDF를 공유하고,
41개 개별 net의 SLA 시각 확률은 각각 Mercury로 직접 계산해 검증한다.
원시 출력의 `EIC` 메시지는 그대로 보존하며 수치 결과는 `RESULT,` 행만 파싱한다.
예외, NaN, 누락 행, 확률 불일치는 실행 실패로 처리한다.

민감도 실험 예(새 폴더에 출력):

```bash
src/srn_model/mercury/.venv/bin/python src/srn_model/mercury/run_mercury.py \
  --search-per-failure 1.5 --mirror-scale 2 \
  --output src/srn_model/mercury/sensitivity
```

## 7. Gmail PDF 주석 반영과 원고 적용

2026-09-12 후속 개정에서 저장소의 `Gmail - Inquiry Regarding Direction and Author Composition for the Follow-up Paper on SRN-based Edge Availability.pdf`
3쪽을 모두 렌더링해 빨간 주석과 표·그림을 확인했다.
국문·영문 모델 절, 보상식, E2 정책 순서, 모델 검증 표·그림, 초록·기여·결론에 반영했다.
새 publication 그림은 `figures/`에 있고 `publication_figures.py`로 재생성한다.
원고용 기호와 실행 이름은 `paper_notation.json`에서 대응한다.

기존 로그정규 DES와 구별되는 `des_validate.py`는 실제 net의 활성 전이와 우선순위를
사건 단위로 시뮬레이션한다. 41개 조합(중첩 25 + S14/S15/S16/S156 16)당 50,000회에서 Mercury와의 최대 보상 차이는
0.002716이며 6표준오차 검증 기준을 모두 통과했다. 결과는 `results/des_comparison.csv`와
`results/des_validation.json`에 보존했다. 기존 200,000회/조합 Monte Carlo 검증도 별도로 유지한다.

```bash
src/srn_model/mercury/.venv/bin/python src/srn_model/mercury/des_validate.py
src/srn_model/mercury/.venv/bin/python src/srn_model/mercury/publication_figures.py
TEXINPUTS='./template/latex:' latexmk -pdf -outdir=build/gmail_en main.tex
TEXINPUTS='./template/latex:' latexmk -pdf -outdir=build/gmail_ko main_ko.tex
```

개정 전 원고는 `snapshots/20260912_before_gmail_revision/`에 보존했다.
6개 VM 실험은 저장된 실측을 사용한 것으로, 이번 모델 개정에서 물리 노드를 다시 실행하지 않았다.
상세 의견 대응표는 `reports/GMAIL_REVIEW_RESPONSE_20260912.md`를 참조한다.
