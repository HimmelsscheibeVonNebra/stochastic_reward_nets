#!/usr/bin/env bash
# 웹 실행기 배포용 사이트 조립 — web/site/ = app/ + runner.jar + Mercury JAR
# 로컬 미리보기: bash web/assemble.sh && python3 web/serve.py
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SITE="$ROOT/web/site"

rm -rf "$SITE"
mkdir -p "$SITE/mercury"
cp -R "$ROOT/web/app/." "$SITE/"
cp "$ROOT/web/runner.jar" "$SITE/runner.jar"
cp "$ROOT/src/srn_model/tools/extracted/environment/Mercury6.2.jar" "$SITE/mercury/Mercury6.2.jar"
echo "assembled: $SITE"
ls -la "$SITE" "$SITE/mercury"
