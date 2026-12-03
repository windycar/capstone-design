# 캡스톤 디자인 1·2

<p align="center">
  <img src="https://repository-images.githubusercontent.com/1091772769/d6fc1996-ce03-421e-bd9f-6500a542db5b" alt="AI 소방 로봇 대표 이미지" width="760" />
</p>

> **기간**: 2025.09 – 2026.01 · **소속**: 조선대학교 전자공학과 캡스톤 디자인  
> **담당 (정용철)**: 메인 펌웨어·제어 로직 개발, 화재 감지 모델 연동 및 시스템 통합  
> **핵심 기술**: `Raspberry Pi 5` `Python` `YOLOv8 (ONNX Runtime)` `OpenCV` `RPi.GPIO` `IR 센서` `2축 서보` `워터펌프`

### 핵심 구현 · 트러블슈팅 요약
- **이중 검증 분사**: 카메라(YOLOv8 ONNX)와 IR 불꽃 센서가 모두 감지한 경우에만 펌프를 작동(AND 조건)시켜 오작동 방지
- **물리 오차 보정**: 물줄기 처짐과 조립 오차를 조이스틱으로 미세 보정하는 동적 영점 조절 및 서보 이동 후 PWM 제어로 떨림 완화
- **전원·시연 안정화**: 전원 불안정 해결을 위해 DC-DC 컨버터 추가, 정지 상태 자동 감지·조준·분사 및 수동 제어 통합 시연 완료

---

Raspberry Pi로 제작한 캡스톤 디자인 프로젝트 두 편의 소스 코드입니다.

| 프로젝트 | 주요 기능 | 실행 파일 |
| --- | --- | --- |
| [캡스톤 디자인 1](capstone-1/) | 게임패드로 주행과 2축 서보 제어, 카메라로 사람 감지 | [`capstone-1/main.py`](capstone-1/main.py) |
| [캡스톤 디자인 2](capstone-2/) | 카메라와 불꽃 센서를 이용한 화재 감지, 모터와 워터펌프 제어 | [`capstone-2/final/main.py`](capstone-2/final/main.py) |

## 실행 환경

Raspberry Pi OS와 Python 3 환경을 사용합니다. 카메라 기능은 Picamera2와 libcamera 바인딩을 사용합니다.

- **1편**은 `RPi.GPIO`, `pigpio`, `evdev`, `pygame`, `tkinter`, `OpenCV`, `NumPy`, `ultralytics`를 사용합니다. `camera.py`에서 `yolov8n.pt`를 불러옵니다. `speaker.py`의 오디오 경로에는 사용할 권한이 있는 WAV 파일을 지정하세요.
- **2편** 최종 코드는 `RPi.GPIO`, `pygame`, `OpenCV`, `NumPy`, `onnxruntime`을 사용합니다. 호환되는 화재 감지 모델을 `capstone-2/final/best_nano_320.onnx`에 준비하세요. 배선은 [핀맵](capstone-2/final/PINMAP.md)을 참고하세요.

하드웨어와 의존성을 준비한 뒤 각 폴더에서 `python3 main.py`로 실행합니다. 2편의 초기 코드는 `capstone-2/`에 있습니다.

## 라이선스

프로젝트 소스 코드와 문서는 [MIT 라이선스](LICENSE)를 따릅니다. 외부 라이브러리와 별도로 준비하는 모델 및 오디오는 각각의 라이선스를 따릅니다.
