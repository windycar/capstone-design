# 캡스톤 디자인 1·2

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
