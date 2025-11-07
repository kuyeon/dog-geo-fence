"""
ESP32-C3FH4 HC-SR04 초음파 센서 거리 측정 메인 프로그램
Echo: D6 핀 (GPIO 6)
Trig: D7 핀 (GPIO 7)
"""

from hc_sr04 import HCSR04
import time

def main():
    """메인 함수"""
    # 초음파 센서 초기화
    # D6 = GPIO 6, D7 = GPIO 7
    sensor = HCSR04(trigger_pin=7, echo_pin=6)
    
    print("초음파 센서 거리 측정 시작")
    print("Ctrl+C로 종료")
    print("-" * 40)
    
    try:
        while True:
            try:
                # 거리 측정 (cm 단위)
                distance_cm = sensor.distance_cm()
                print(f"거리: {distance_cm:.2f} cm")
                
            except OSError as e:
                if 'Out of range' in str(e):
                    print("거리 측정 범위를 벗어났습니다 (2cm ~ 4m)")
                else:
                    print(f"측정 오류: {e}")
            
            time.sleep(0.5)  # 0.5초마다 측정
            
    except KeyboardInterrupt:
        print("\n측정 종료")


if __name__ == "__main__":
    main()

