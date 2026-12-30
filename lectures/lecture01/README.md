# 1회차 샘플 패키지 — 장비 한 대 Petri net

이론 교안: [THEORY.md](THEORY.md)

1회차 실습 "첫 Petri net"의 모델·실행기·기록을 하나로 묶은 패키지.
슬라이드 덱(`slides/lecture01_first_petri_net.pptx`)에 인용한 모든 실제
실행값이 여기서 재현된다.

## 빠른 시작

```bash
cd lectures/lecture01
python3 run_sample.py
```

동봉 Mercury 6.2 JAR과 Java 8을 자동으로 찾아 `models/`의 4개 모델을 실행하고,
출력을 `results/`에 보존한 뒤 계획서의 해석 기준값과 자동 대조한다.
Java 위치가 다르면 `MERCURY_JAVA=/path/to/java8/bin/java python3 run_sample.py`.

## 구성

| 경로 | 내용 |
|---|---|
| `models/single_machine_up_start.mry` | 장비 한 대, 작동 시작 M0=(1,0), 시점 1–200h |
| `models/single_machine_down_start.mry` | 같은 모델, 고장 시작 M1=(0,1) |
| `models/curve_up.mry` / `curve_down.mry` | 그래프용 0–60h 1h 간격(슬라이드 52장) |
| `results/` | 실제 stdout/stderr 원본 + `execution.json`(명령·JAR 해시·Java 버전) |
| `deck/` | 슬라이드 덱 빌드 스크립트와 매뉴얼 추출 그림 |

## 모델 요약

```
SPN SingleMachine {
  place Up(tokens=1 또는 0);  place Down(tokens=0 또는 1);
  timedTransition Fail(inputs=[Up],   outputs=[Down], delay=100);   # 평균 작동 100h
  timedTransition Repair(inputs=[Down],outputs=[Up],  delay=10);    # 평균 수리 10h
  metric avail = transientAnalysis(time=evalTime, expression="P{#Up=1}");
}
```

## 기준값 대조표 (run_sample.py가 자동 검증)

| 검증 항목 | 해석 기준값 | 실제 실행값 | 오차 |
|---|---:|---:|---:|
| 고장 시작, t=10h 작동 확률 | 0.606481 | 0.606480812 | 2.0e-7 |
| 작동 시작, t=10h 작동 확률 | 0.939352 | 0.939351948 | 5e-8 |
| t=200h 수렴값(두 모델 공통) | 10/11 = 0.909091 | 0.909091003 / 0.909090912 | < 1e-7 |

오차는 Mercury transient 수치해석 기본 정밀도(10^-7)와 일치한다.
정상상태 확률 10/11의 유도(πQ=0)는 7회차에서 다룬다.

## 슬라이드 덱 재현

```bash
cd deck
python3 build_deck.py        # -> ../../slides/lecture01_first_petri_net.pptx
```

`deck_lib.py`(공통 레이아웃·Petri net 모식도), `slides_a.py`(1–30장),
`slides_b.py`(31–55장). 섹션 구성은 A 도입(1–5), **B SRN이란 무엇인가(6–10,
왜 확률 모델인가·Petri net 유래·PN→SPN→SRN 계보·보상·과정 로드맵)**,
C Petri net 기초(11–19), D 설계(20–28), E Mercury 모델 만들기(29–41),
F Token Game(42–48), G 실행과 결과(49–53), H 마무리(54–55)다.
`deck/figs/`의 Mercury 화면은 동봉 공식 매뉴얼
(`src/srn_model/tools/extracted/distribution/Mercury6.2-no-jre/Manual_Mercury_6_2.pdf`)에서
추출한 Figure 6, 11, 41, 44, 49, 53, 94, 98, 99다.
10장의 연구 사례 그림은 패키지 내 연구 자산
`src/srn_model/mercury/recovery_srn.png`를 사용했다.

## 비고

- `T-TransientAnalysis.txt`는 Mercury CLI가 마지막 실행에 대해 남기는
  Uniformization 시계열 파일이다(실행할 때마다 덮어써짐).
- GUI 프로젝트(`.xml`) 캡처는 강의 환경에서 추가 촬영한다. 슬라이드의
  화면 이미지는 공식 매뉴얼 그림이며 출처를 각 장에 표기했다.
