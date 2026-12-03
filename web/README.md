# Mercury 웹 실행기

로컬에 Java(JVM)를 설치하지 않고 브라우저에서 바로 Mercury 6.2 CLI 모델을 실행할 수 있는 정적 웹 앱입니다. [CheerpJ 5.0](https://cheerpj.com/) WebAssembly Java 8 런타임으로 동봉된 `Mercury6.2.jar`을 브라우저에서 직접 구동합니다.

## 구성

- `app/` — 프론트엔드 (`index.html`, `style.css`, `presets.js`, `app.js`)
  - 1회차 수업 예제 4종 프리셋(작동/고장 시작 시점 및 곡선)
  - `.mry` 모델 편집기 + Mercury 실행 출력(stdout)
  - `RESULT,<계열>,<시간>,<값>` 출력 자동 파싱, 시계열 그래프 / 표 전환
  - 장비 한 대 Petri net 미니 Token Game(클릭 발화, marking·토큰 보존 확인)
- `runner/Runner.java`, `runner.jar` — CheerpJ 환경에서 `org.modcs.MercuryMain`의 표준 출력/오류를 `/files/web_output.txt`로 수집하는 얇은 래퍼
- `assemble.sh` — `web/site/`에 정적 사이트를 조립하는 스크립트(`app/` + `runner.jar` + `Mercury6.2.jar`)

## 로컬 실행

```bash
bash web/assemble.sh
python3 web/serve.py
```

브라우저에서 `http://127.0.0.1:8765/`를 열면 최초 1회 CheerpJ 런타임과 JAR을 내려받은 뒤 바로 모델을 실행할 수 있습니다. (CheerpJ는 JAR 스트리밍에 HTTP `Range` 헤더가 필요하므로 기본 `python3 -m http.server` 대신 동봉된 `web/serve.py`를 사용하세요.)

## 참고 사항

- **GUI vs CLI**: `Mercury6.2.jar`의 데스크톱 편집기는 JavaFX 기반이어서 브라우저에서 그대로 띄우기 어렵습니다. 이 웹 앱은 headless 검증된 Mercury CLI 엔진(`-cli`)을 브라우저에서 실행해 데스크톱과 동일한 수치 결과를 제공합니다.
- **GitHub Pages 배포**: `.github/workflows/pages.yml`이 `main` 푸시 시 `web/assemble.sh`로 정적 사이트를 빌드해 GitHub Pages에 배포합니다. (단, GitHub Free 플랜의 `private` 저장소는 Pages가 제한되므로 공개 저장소 전환 또는 Team/Enterprise 플랜, 혹은 Cloudflare Pages / Netlify 등 별도 정적 호스팅이 필요합니다.)
- **래퍼 재컴파일** (Java 8+ 필요):
  ```bash
  javac -source 8 -target 8 -cp src/srn_model/tools/extracted/environment/Mercury6.2.jar web/runner/Runner.java
  jar cf web/runner.jar -C web/runner modcsweb
  ```
