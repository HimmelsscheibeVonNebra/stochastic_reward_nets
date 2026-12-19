# 연구 트랙 실습 안내 (8회)

> 8회 연구 트랙의 실습이다. 18회 기본 과정의 실습은 `lectures/lectureNN/`에 있다.

모든 명령은 패키지 루트에서 실행한다. `M=src/srn_model/mercury`로 설정하면 경로를 줄일 수 있다. 기존 결과를 읽는 스크립트 중에는 `results/` 또는 `results_v2/`를 고정 참조하는 것이 있으므로 `--output runs/...` 결과와 혼동하지 않는다. 그림·DES 코드를 수정해 다른 출력 폴더를 읽을 경우 제출 코드와 보고서에 그 경로를 기록한다.

## 1. 설치와 첫 net

README대로 가상환경을 만든다. Java 8의 `-version`과 Python 버전을 기록하고 단위 테스트를 실행한다. `results/image_aware.mry`에서 cached와 pull net을 하나씩 찾아 초기 marking·timed·immediate 전이를 표시한다. 수업용 사본에 control→running→ready의 최소 net을 작성해 기본 모델과 비교한다. 원본 결과와 학생 출력은 분리한다.

완료 기준: 최소 모델의 상태·이벤트 의미가 정의되고, 원본 CLI 실행 또는 보존 결과 읽기가 재현된다. Java 실행이 불가능하면 보존 결과로 개념 실습을 진행하되 실제 실행 검증 여부를 구분한다.

## 2. 구조와 반례

P2/P3/P5 × CF1/CF5/S14/S156의 12개 조합을 실행 전에 예측한다. `test_model.py`의 `explore`를 읽어 reachable marking을 추적한다. mirror/spare를 각각 독립으로 살려두는 잘못된 VM6 초기 marking을 넣고 왜 시스템 의미와 어긋나는지 설명한다. 읽기 self-loop를 삭제했을 때 자원 보존 검사가 실패하는지도 확인한다.

완료 기준: 예상과 실행 결과의 차이를 설명하고 ready/blocked, 자원 불변량과 복구 토큰 합=1을 검증한다.

## 3. CTMC 계산

cached와 primary-pull 각각의 위상 평균을 구하고 rate=1/mean을 계산한다. 흡수 상태를 포함한 Q의 행 합이 0인지 확인한다. SciPy 행렬지수로 t=5,10,20,30초의 ready 확률을 계산해 Mercury와 비교한다. 수치 허용오차와 사용한 파라미터를 기록한다.

완료 기준: Q와 초기분포를 제출하고 Mercury/CTMC 차이와 단위(s, s⁻¹)를 표시한다.

## 4. 보상

F(30)과 I-COA를 따로 계산한다. cached/pull/blocked에 대해 보상 범위 [0,1]을 확인한다. 0.1초와 0.2초 격자의 적분 차이를 기록한다. 동일 평균을 가진 고정 deadline과 지수 timeout이 왜 같은 사건이 아닌지 짧게 설명한다.

완료 기준: 성공확률을 보상에 다시 곱하는 이중 반영이 없고, 시간초과와 경로 부재가 구분된다.

## 5. 보정 데이터 감사

`data/srn_3090_e7/summary/phase_breakdown.csv`에서 각 컨트롤러의 CF1 P2–P5만 선택한다. probe/start/health/failover는 4개 셀 평균, pull은 P2/P4 셀 평균으로 보정한다. `calibrate_cf1`과 일치하는지 확인한다. CF3/CF5를 보정에서 제외했다는 근거, 비단조 timestamp 제외 규칙, 셀 비가중 평균과 trial 가중 평균의 차이를 기록한다.

완료 기준: 모든 파라미터에 데이터 출처·단위·선택 규칙이 있고 감지 시간이 포함되는지 명시한다.

## 6. 세 종류의 검증

```bash
.venv/bin/python -m unittest discover -s src/srn_model/mercury -p 'test_model*.py' -v
.venv/bin/python src/srn_model/mercury/run_mercury.py --output runs/lab6-v1
.venv/bin/python src/srn_model/mercury/run_mercury_v2.py --output runs/lab6-v2
```

`des_validate.py`와 `des_validate_v2.py`는 기본 보존 결과 폴더를 읽으므로 실행 전 입력 경로를 확인한다. Monte Carlo의 표본 수·seed·표준오차와 실제 솔버 간 허용오차를 코드에서 찾아 기록한다. out-of-sample 예측과 per-CF probe 진단을 구분해 실측 오차를 분석한다.

완료 기준: 구조 검증/수치 해법 비교/실측 예측을 별도 표로 제출한다. 솔버 간 일치만으로 모델의 현실 적합성을 주장하지 않는다.

## 7. 통제된 민감도

v1의 mirror 배율 b∈{0.5,1,2,4}를 비교하고, 제어 지연 계수 a∈{0,1.5,3}와 교차한다. 다른 파라미터와 표본 수를 고정하고 각 조합을 `runs/b1-a0`처럼 독립 폴더에 출력한다.

```bash
.venv/bin/python src/srn_model/mercury/run_mercury.py --mirror-scale 2 --search-per-failure 1.5 --output runs/b2-a1_5
```

a는 v1 민감도 계수이며 v2의 CF1 보정값과 섞지 않는다. 모델 확장은 수정 전 예상 결과, 불변량, 새 경계 사례를 먼저 적는다.

완료 기준: 축·단위·기준선이 있는 그림, 결론이 바뀌는 영역 또는 바뀌지 않는 이유, 프로젝트 가설을 제출한다.

## 8. 재현 패키지

프로젝트 폴더에 README, 코드 변경, 입력 출처, 환경 버전, 실행 명령, 결과 CSV, 그림, 4–6쪽 보고서를 포함한다. 동료가 새 출력 폴더에서 다시 실행하고 두 개 이상의 경계 사례를 확인한다. 발표 10분, 질의 5분으로 운영한다.

완료 기준: 실행 로그와 결과가 연결되고, 보정/평가 분리·분포 가정·모델 범위·미해결 한계가 보고서에 명시된다.
