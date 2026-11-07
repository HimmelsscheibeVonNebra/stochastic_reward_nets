# 분리 패키지 검증 (2026-11-07)

- 최종 복사 위치에서 구조·보정 관련 단위 테스트 18개 통과.
- 동봉 JAR와 Java 8을 사용한 v1 전체 41개 net 재계산 통과. 조합별 Monte Carlo 200,000회, CTMC·격자 적분 검증 포함. 결과: `runs/verified-v1/validation.json`.
- 최종 복사 위치의 JAR·Java·입력 데이터로 P5/CF1 대표 CLI 재실행 통과. CTMC 대비 CDF 오차 약 4.41e-8. 결과: `CLI_SMOKE.json`.
- v2 전체 재계산은 장시간 실행으로 중단했으며 완료 검증으로 표시하지 않는다. v2 구조·보정 단위 테스트는 통과했고 기존 연구 결과는 results_v2에 보존되어 있다.
- Python 검증에는 원 프로젝트에 설치된 NumPy/SciPy 환경을 사용했다. 새 가상환경 설치는 README의 절차를 따른다.
- 검증 실행 로그의 /private/tmp 경로는 분리 검증 당시 경로다. 재실행은 루트 README의 상대 경로 명령을 사용한다.
