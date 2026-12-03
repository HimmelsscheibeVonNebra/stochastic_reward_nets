// 1회차 예제 모델 — lectures/lecture01/models 에서 생성됨
const PRESETS = [
  {
    "id": "curve_down",
    "name": "장비 한 대 · 고장 시작 곡선 (0–60h)",
    "code": "evalTime=1.0;\nSPN SingleMachine {\n place Up(tokens=0);\n place Down(tokens=1);\n timedTransition Fail(inputs=[Up], outputs=[Down], delay=100);\n timedTransition Repair(inputs=[Down], outputs=[Up], delay=10);\n metric avail = transientAnalysis(time=evalTime, expression=\"P{#Up=1}\");\n}\nfor evalTime in [0.0,1.0,2.0,3.0,4.0,5.0,6.0,7.0,8.0,9.0,10.0,12.0,15.0,20.0,25.0,30.0,40.0,50.0,60.0] {\n result = solve(SingleMachine,avail);\n println(\"RESULT,curve_down,\"..evalTime..\",\"..result);\n}\n"
  },
  {
    "id": "curve_up",
    "name": "장비 한 대 · 작동 시작 곡선 (0–60h)",
    "code": "evalTime=1.0;\nSPN SingleMachine {\n place Up(tokens=1);\n place Down(tokens=0);\n timedTransition Fail(inputs=[Up], outputs=[Down], delay=100);\n timedTransition Repair(inputs=[Down], outputs=[Up], delay=10);\n metric avail = transientAnalysis(time=evalTime, expression=\"P{#Up=1}\");\n}\nfor evalTime in [0.0,1.0,2.0,3.0,4.0,5.0,6.0,7.0,8.0,9.0,10.0,12.0,15.0,20.0,25.0,30.0,40.0,50.0,60.0] {\n result = solve(SingleMachine,avail);\n println(\"RESULT,curve_up,\"..evalTime..\",\"..result);\n}\n"
  },
  {
    "id": "single_machine_down_start",
    "name": "장비 한 대 · 고장 시작 (t=1–200h)",
    "code": "evalTime=1.0;\nSPN SingleMachine {\n place Up(tokens=0);\n place Down(tokens=1);\n timedTransition Fail(inputs=[Up], outputs=[Down], delay=100);\n timedTransition Repair(inputs=[Down], outputs=[Up], delay=10);\n metric avail = transientAnalysis(time=evalTime, expression=\"P{#Up=1}\");\n}\nfor evalTime in [1.0,2.0,5.0,10.0,20.0,50.0,100.0,200.0] {\n result = solve(SingleMachine,avail);\n println(\"RESULT,down_start,\"..evalTime..\",\"..result);\n}\n"
  },
  {
    "id": "single_machine_up_start",
    "name": "장비 한 대 · 작동 시작 (t=1–200h)",
    "code": "evalTime=1.0;\nSPN SingleMachine {\n place Up(tokens=1);\n place Down(tokens=0);\n timedTransition Fail(inputs=[Up], outputs=[Down], delay=100);\n timedTransition Repair(inputs=[Down], outputs=[Up], delay=10);\n metric avail = transientAnalysis(time=evalTime, expression=\"P{#Up=1}\");\n}\nfor evalTime in [1.0,2.0,5.0,10.0,20.0,50.0,100.0,200.0] {\n result = solve(SingleMachine,avail);\n println(\"RESULT,up_start,\"..evalTime..\",\"..result);\n}\n"
  }
];
