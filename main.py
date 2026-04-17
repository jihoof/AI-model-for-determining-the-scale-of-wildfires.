import board
import busio
import adafruit_mlx90614
import time
import pandas as pd

# I2C 통신 설정
i2c = busio.I2C(board.SCL, board.SDA)``
sensor = adafruit_mlx90614.MLX90614(i2c)

data_log = []

print("데이터 수집 시작... (Ctrl+C로 종료)")

try:
    while True:
        # 이 라이브러리는 get_obj_temp() 대신 .object_temperature 속성을 사용합니다.
        obj_temp = sensor.object_temperature
        amb_temp = sensor.ambient_temperature
        
        # 데이터 저장
        current_time = time.time()
        diff = obj_temp - amb_temp
        data_log.append([current_time, amb_temp, obj_temp, diff])
        
        print(f"시간: {current_time:.2f} | 대상: {obj_temp:.2f}C | 주변: {amb_temp:.2f}C | 차이: {diff:.2f}")
        
        # 100개마다 중간 저장 (1000개는 너무 오래 걸릴 수 있으니 테스트용으로 조정)
        if len(data_log) % 100 == 0:
            df = pd.DataFrame(data_log, columns=['timestamp', 'ambient', 'object', 'diff'])
            df.to_csv("fire_data_sample.csv", index=False)
            print("--- 데이터 파일 저장 완료 ---")
             
        time.sleep(1) 
except KeyboardInterrupt:
    # 종료 시 남은 데이터 최종 저장
    df = pd.DataFrame(data_log, columns=['timestamp', 'ambient', 'object', 'diff'])
    df.to_csv("fire_data_sample.csv", index=False)
    print("\n수집 종료 및 최종 저장 완료")
except Exception as e:
    print(f"오류 발생: {e}")