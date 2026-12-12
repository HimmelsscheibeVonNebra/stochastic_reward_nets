# Mercury 기반 확률적 시스템 모델링 실습

대학원생 대상 8회 집중 수업을 위한 독립 실행 패키지. 수업 흐름은 [수업 계획서](SYLLABUS.md), 실습 과제는 [LABS.md](LABS.md)를 참조한다.

## 빠른 시작

패키지 루트에서 실행한다. Python 3.11 이상을 권장하며, 패키지 설치에는 네트워크가 필요하다.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r src/srn_model/mercury/requirements.txt
.venv/bin/python -m unittest discover -s src/srn_model/mercury -p 'test_model*.py' -v
.venv/bin/python src/srn_model/mercury/run_mercury.py --output runs/v1
.venv/bin/python src/srn_model/mercury/run_mercury_v2.py --output runs/v2
```

기본 실행은 조합별 Monte Carlo 200,000회를 포함한다. 첫 실행은 `--samples 10000`으로 줄일 수 있으나 통계 오차가 커지며 검증 기준도 확인해야 한다. 실행 시간은 환경에 따라 달라진다. 원본 결과는 `src/srn_model/mercury/results`와 `results_v2`에 보존되어 있으므로 새 실험에는 `--output runs/실험명`을 사용한다.

### Java와 Mercury

`src/srn_model/tools/extracted/environment/Mercury6.2.jar`와 Java 8을 동봉했다. macOS Apple Silicon 번들(`extracted/java8/`)과 Linux x64 Zulu 8(`extracted/java8-linux/`) 모두 실행기가 자동 탐색한다. 다른 플랫폼에서는 해당 플랫폼의 Java 8을 준비하고 `MERCURY_JAVA` 환경변수 또는 `--java /path/to/java8/bin/java`로 지정한다. 시스템 Java 설정은 바꾸지 않는다. Java 26에서는 기존 Mercury의 BASE64Encoder 의존성 문제가 관찰되었다.

**git 저장소에는 Java 8 두 벌(`extracted/java8/`, `extracted/java8-linux/`)과 원본 ZIP 2개가 포함되지 않는다**(용량 문제로 `.gitignore` 처리, 로컬 패키지에만 있음). 클론한 환경에서는 Zulu 8 빌드를 따로 받아 `MERCURY_JAVA` 환경변수 또는 `--java` 옵션으로 지정하면 된다.

원 배포 ZIP 두 개와 `extracted/distribution`, `extracted/manual.txt`도 포함했다. Python 실행기는 Mercury CLI를 호출한다. GUI 수업은 배포본의 설명을 확인해 별도로 구성한다. 이 패키지의 검증 범위는 CLI 모델링 실습이다.

## 구성

- `src/srn_model/mercury/`: 모델 생성기, CTMC·Monte Carlo·DES 검증, 단위 테스트, 그림과 기존 결과.
- `src/srn_model/tools/`: Mercury 배포본, JAR, Java 8, 매뉴얼.
- `data/`: 모델 실행·실측 비교에 필요한 보정 데이터 및 E7/E8 원시 기록.
- `lectures/`: 회차별 강의 실습 패키지. `lecture01`–`lecture18`이 각각 모델(`models/*.mry`), 원커맨드 실행기 `run_sample.py`(기준값 자동 검증), 실행 기록(`results/`), 슬라이드 빌드 스크립트(`deck/`)로 구성된다.
- `lectures/common/`: 회차 공용 자산 — 덱 레이아웃 라이브러리 `deck_lib.py`(1회차 라이브러리 + 범용 Petri net 그리기·CTMC 상태그래프·손계산·행렬 헬퍼), 공통 Mercury 실행기 `run_mercury.py`, 매뉴얼 추출 화면 `figs/`(32종).
- `slides/`: 회차별 슬라이드 덱 산출물(각 회차 `.pptx` 및 대조용 PDF).
- `web/`: Java 설치 없이 브라우저에서 Mercury 6.2 CLI를 실행하는 CheerpJ 기반 웹 실행기(`app/`, `runner/`, `assemble.sh`, `serve.py`, GitHub Pages 워크플로우). 자세한 사용법은 [web/README.md](web/README.md)를 참조한다.
- `SYLLABUS.md`: 목표, 8회 수업 구성, 평가 및 운영안.
- `LABS.md`: 회차별 실습 절차와 제출 기준.
- `docs/PROVENANCE.json`: 복사 출처와 파일별 SHA-256. 논문 저장소와 연결된 심볼릭 링크 없이 복사했다.

코드의 상대 경로 호환성을 위해 원래 `src/`와 `data/` 계층을 유지했다. 논문 원고, 메일, 서버 접속 설정, 기존 Python 가상환경은 포함하지 않았다. 내부 README/결과 보고서는 연구 당시 기록이므로 원 저장소의 원고·메일 링크가 남을 수 있다. 수업의 시작 문서는 이 README다.

## 결과를 읽는 기준

v1은 제어 잔차를 하나의 위상으로 둔 기초 사례, v2는 probe와 주소 failover를 분리한 확장 사례다. 여기서 산출하는 ready 확률과 I-COA는 특정 장애 직후의 조건부 복구 에피소드 지표이며 장기 정상상태 가용성이 아니다. 수치 해법 간 일치와 실측 예측 정확도를 따로 평가한다.
