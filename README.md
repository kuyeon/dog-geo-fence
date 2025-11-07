# ESP32-C3FH4 HC-SR04 초음파 센서 초음파 발생

ESP32-C3FH4 보드에서 마이크로파이썬을 사용하여 HC-SR04 초음파 센서로 초음파 펄스를 발생시키는 코드입니다.

## 하드웨어 연결

- **Trig 핀**: D7 (GPIO 7)
- **Echo 핀**: 연결하지 않음 (미사용)
- **VCC**: 5V
- **GND**: GND

## 사용 방법

1. 마이크로파이썬 펌웨어를 ESP32-C3FH4 보드에 설치합니다.

2. `ultrasonic_sensor.py` 파일을 ESP32 보드에 업로드합니다:
   ```bash
   mpremote cp ultrasonic_sensor.py :
   ```

3. 코드 실행:
   ```bash
   mpremote run ultrasonic_sensor.py
   ```

또는 REPL에서 직접 실행:
```python
from ultrasonic_sensor import UltrasonicEmitter
import time

emitter = UltrasonicEmitter(trig_pin=7)

while True:
    emitter.emit_ultrasonic()
    print("초음파 펄스 발생")
    time.sleep(0.5)
```

## 코드 설명

- `UltrasonicEmitter` 클래스: 초음파 발생기를 제어하는 클래스
- `emit_ultrasonic()`: Trig 핀에 신호를 보내 초음파 펄스를 발생시킴
- `trigger()`: `emit_ultrasonic()`의 간단한 별칭
- 초음파 발생 주기: 0.5초마다 발생 (변경 가능)

## 주의사항

- HC-SR04는 5V로 동작하지만, ESP32-C3FH4의 GPIO는 3.3V입니다.
- Trig 핀은 출력 핀이므로 직접 연결해도 일반적으로 문제없지만, 안전을 위해 레벨 시프터를 사용하는 것을 권장합니다.
- 이 코드는 초음파만 발생시키며, 거리 측정은 하지 않습니다.

