"""Run a simple wind-speed scenario against the AC louver controller."""

import time
from datetime import datetime

from ac_controller import ACController


def run_simulation(interval_seconds: float = 0.5) -> None:
    """Print louver changes as the simulated wind speed rises and falls."""
    # 정상 풍속에서 강풍이 발생한 뒤 다시 잦아드는 시나리오입니다.
    wind_scenario = [2.4, 3.1, 4.8, 5.0, 6.3, 5.4, 4.6, 3.2, 2.5]
    controller = ACController(wind_speed_threshold=5.0)

    print("에어컨 루버 제어 시뮬레이션 시작 (강풍 기준: 5.0 m/s 이상)")
    for wind_speed in wind_scenario:
        controller.update_wind_speed(wind_speed)
        status = controller.get_status()
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(
            f"[{timestamp}] 풍속: {status['wind_speed']:.1f} m/s | "
            f"루버: {status['louver_state']} "
            f"({status['louver_angle']}도)"
        )
        time.sleep(interval_seconds)

    print("시뮬레이션 종료")


if __name__ == "__main__":
    run_simulation()
