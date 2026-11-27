"""Air-conditioner louver control based on measured wind speed."""

import math


class ACController:
    """Monitor wind speed and adjust the louver angle accordingly."""

    def __init__(
        self,
        wind_speed_threshold: float = 5.0,
        open_angle: int = 90,
    ) -> None:
        if not math.isfinite(wind_speed_threshold) or wind_speed_threshold < 0:
            raise ValueError("wind_speed_threshold must be a finite, non-negative number")
        if open_angle <= 0 or open_angle > 180:
            raise ValueError("open_angle must be between 1 and 180 degrees")

        self.wind_speed_threshold = wind_speed_threshold
        self.open_angle = open_angle
        self._wind_speed = 0.0
        self._louver_angle = open_angle

    def update_wind_speed(self, wind_speed: float) -> None:
        """Record a wind-speed reading and update the louver position."""
        if not math.isfinite(wind_speed) or wind_speed < 0:
            raise ValueError("wind_speed must be a finite, non-negative number")

        self._wind_speed = wind_speed
        if wind_speed >= self.wind_speed_threshold:
            self._louver_angle = 0
        else:
            self._louver_angle = self.open_angle

    def get_status(self) -> dict[str, float | int | str]:
        """Return the latest wind speed and louver state."""
        state = "닫힘" if self._louver_angle == 0 else "열림"
        return {
            "wind_speed": self._wind_speed,
            "louver_angle": self._louver_angle,
            "louver_state": state,
        }
