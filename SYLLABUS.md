# 수업 계획서: SRN과 Mercury로 배우는 확률적 시스템 모델링

확률적 보상망(Stochastic Reward Net, SRN)으로 시스템의 고장·수리·대기를 모델링하고, Mercury 6.2로 해석해 결과를 손계산과 대조하는 18회 과정이다.

회차마다 다른 시나리오로 배우는 [웹 강의](https://himmelsscheibevonnebra.github.io/courses/stochastic-reward-nets/)도 같은 순서로 되어 있다.

## 운영

- **분량:** 주 1회, 회당 180분, 18회(총 54시간).
- **대상:** 학부 고학년 또는 대학원 입문생.
- **선수 지식:** 확률변수, 지수분포, 기초 행렬 연산. Petri net과 CTMC 경험은 필요 없다.
- **진행 방식:** 강사가 빈 모델이나 앞 회차의 기준 모델에서 출발해 예제를 만들고 실행한다. 학생은 실행 전에 다음 발화, 모델의 변화, 결과의 방향을 예측한다. 실습은 회차 슬라이드 안에서 끝난다.
- **평가:** 정해 두지 않았다. 과제와 시험은 개설할 때 정한다.

## 학습 목표

1. 상태, 사건, 자원 제약을 place, transition, arc, marking으로 표현한다.
2. 지수 전이의 평균 지연과 전이율을 환산하고, 작은 SPN의 CTMC 생성행렬을 유도한다.
3. marking에 보상을 부여해 확률, 기대 개수, 누적 시간을 정의하고 Mercury 지표식으로 표현한다.
4. 정상상태·과도·흡수 분석과 시뮬레이션이 답하는 질문을 구분한다.
5. Mercury 결과를 손계산, 토큰 보존, 경계 사례 또는 수치해석과의 대조로 검증한다.

## 회차 구성

각 회차는 이론 교안(표의 주제 링크), 슬라이드 덱 하나(`slides/`), 실습 패키지 하나(`lectures/lectureNN/`)로 이루어진다. 교안은 핵심 개념, 손계산, 깊이 보기, 흔한 오해, 심화 문제를 담는다.

| 회차 | 주제 | 핵심 예제 | 실습 모델 (`models/`) |
|---:|---|---|---|
| 1 | [첫 Petri net](lectures/lecture01/THEORY.md) | 장비 한 대의 작동·고장, 작동 시작과 고장 시작 비교 | `single_machine_up_start`, `single_machine_down_start`, `curve_up`, `curve_down` |
| 2 | [시간 전이와 발화 경쟁](lectures/lecture02/THEORY.md) | 평균 지연을 전이율로 환산, 두 전이의 경쟁 | `race`, `race25`, `race_curve` |
| 3 | [즉시 전이의 가중치와 우선순위](lectures/lecture03/THEORY.md) | 가중치 1 대 3 분기, 우선순위 상향 | `branch_equal`, `branch_weight`, `branch_priority` |
| 4 | [공유 자원과 동시성](lectures/lecture04/THEORY.md) | 장비 두 대와 수리 인력 한 명, 가드와 inhibitor arc | `shared2`, `shared2_curve`, `inhibit_ok`, `inhibit_blocked` |
| 5 | [도달 가능 marking과 불변량](lectures/lecture05/THEORY.md) | marking 열거, 인력 반환 arc가 빠진 모델 | `shared2`, `shared2_broken`, `broken_curve` |
| 6 | [SPN에서 CTMC로](lectures/lecture06/THEORY.md) | 즉시 분기를 없애고 생성행렬 Q 유도 | `branch_vs_direct` |
| 7 | [정상상태 분포](lectures/lecture07/THEORY.md) | πQ = 0 풀이, 수리시간 10시간과 20시간 | `steady_delay10`, `steady_delay20`, `steady_curve` |
| 8 | [SRN과 보상](lectures/lecture08/THEORY.md) | 가용 여부 보상과 작동 대수 보상 | `rewards2` |
| 9 | [정상상태 보상으로 설계 비교](lectures/lecture09/THEORY.md) | 수리 인력 한 명과 두 명 | `shared2_r1`, `shared2_r2` |
| 10 | [과도해석과 누적 보상](lectures/lecture10/THEORY.md) | 시점 작동 확률, 첫 10시간의 기대 가동시간 | `points_down`, `curve_down`, `grid_fine` |
| 11 | [흡수와 최초 도달](lectures/lecture11/THEORY.md) | 최초 고장에서 멈추는 모델과 수리를 계속하는 모델 | `norep_up`, `norep_curve`, `rep_up` |
| 12 | [과도 시뮬레이션과 신뢰구간](lectures/lecture12/THEORY.md) | 수치해석 값과 표본 크기별 추정값 비교 | `surv_ref` |
| 13 | [정상상태 시뮬레이션과 워밍업](lectures/lecture13/THEORY.md) | 워밍업 길이와 관측 길이의 영향 | `stsim_w0`, `stsim_w50`, `stsim_w5000` |
| 14 | [평균이 같은 지수·Erlang 수리](lectures/lecture14/THEORY.md) | 평균 10시간 지수와 2단계 Erlang | `exp_repair`, `erlang2_repair` |
| 15 | [유한 용량 대기열](lectures/lecture15/THEORY.md) | M/M/1/1 손계산, M/M/1/2 모델 | `mm11`, `mm12` |
| 16 | [민감도와 오류 진단](lectures/lecture16/THEORY.md) | 용량과 서비스 지연 변경, 흔한 모델 오류 진단 | `mm11`, `mm12`, `mm13`, `mm12_s05`, `mm12_broken` |
| 17 | [종합 예제 ① 공유 수리](lectures/lecture17/THEORY.md) | 수리 인력 추가가 가용도에 주는 효과 | `shared2_r1`, `shared2_r2`, `shared2_r3` |
| 18 | [종합 예제 ② 대기열 용량 선택](lectures/lecture18/THEORY.md) | 차단 확률 목표에 맞는 용량 고르기 | `mm11`, `mm12`, `mm13`, `mm14` |

회차당 약 50장이며 구성은 도입 5장, 개념과 손계산 9장, 모델 정의 9장, Mercury 모델 작성 12장, 실행과 결과 8장, 조건 변경 비교 5장, 요약과 확인 문제 2장이다. 자세한 제작 기준과 강사용 검산 기준값은 [slide_making_plan.md](slide_making_plan.md)에 있다.

## 실습 방법

회차 폴더에서 실행기 하나를 돌린다. 실행기는 모델을 Mercury로 실행하고 출력을 `results/`에 남긴 뒤 기준값과 자동으로 대조한다.

```bash
cd lectures/lecture07
python3 run_sample.py
```

Java 8이 필요하다. 준비 방법은 [README.md](README.md)의 "Java와 Mercury"를 본다.

## Mercury CLI의 한계 때문에 바꾼 회차

- **3회, 6회:** 즉시 전이의 분기 확률은 정상상태 해석이 아니라 충분히 긴 시점의 과도해석으로 읽는다.
- **12회:** Mercury CLI의 과도 시뮬레이션 대신 Python 몬테카를로를 쓴다. Mercury는 기준이 되는 수치해석 값만 계산한다.

## 관련 자료

- **연구 트랙(8회):** 컨테이너 장애 복구 모델을 실측 데이터로 보정하고 검증하는 대학원 연구 과정. 계획서는 [docs/research-track/SYLLABUS.md](docs/research-track/SYLLABUS.md), 실습은 [docs/research-track/LABS.md](docs/research-track/LABS.md)다. 18회 과정을 마친 뒤의 심화 과정으로 쓸 수 있다.
- **웹 실행기:** 설치 없이 브라우저에서 Mercury CLI를 실행한다([web/README.md](web/README.md)). 프리셋은 1회차 예제만 들어 있다.
- **Mercury 6.2 매뉴얼:** `src/srn_model/tools/extracted/manual.txt`.
