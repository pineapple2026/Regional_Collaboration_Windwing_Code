"""Tkinter GUI simulator for the air-conditioner louver controller."""

import tkinter as tk

from ac_controller import ACController


class ACSimulatorGUI:
    """Display and control the AC louver with an interactive wind-speed slider."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("에어컨 루버 제어 시뮬레이터")
        self.root.resizable(False, False)

        self.controller = ACController(wind_speed_threshold=5.0)

        tk.Label(
            root,
            text="에어컨 루버 제어 시뮬레이터",
            font=("맑은 고딕", 16, "bold"),
        ).pack(pady=(14, 4))
        tk.Label(
            root,
            text="풍속이 5.0 m/s 이상이면 루버가 닫힙니다.",
            font=("맑은 고딕", 10),
        ).pack()

        self.canvas = tk.Canvas(
            root,
            width=500,
            height=270,
            bg="#f2f5f8",
            highlightthickness=0,
        )
        self.canvas.pack(padx=16, pady=10)

        self.wind_label = tk.Label(
            root,
            text="현재 풍속: 0.0 m/s",
            font=("맑은 고딕", 13, "bold"),
        )
        self.wind_label.pack(pady=(0, 3))

        self.status_label = tk.Label(
            root,
            text="루버 상태: 열림 (90도)",
            font=("맑은 고딕", 12, "bold"),
            fg="#16834a",
        )
        self.status_label.pack(pady=3)

        self.wind_scale = tk.Scale(
            root,
            from_=0.0,
            to=10.0,
            resolution=0.1,
            orient=tk.HORIZONTAL,
            length=420,
            showvalue=True,
            label="풍속 조절 (m/s)",
            command=self.on_wind_changed,
        )
        self.wind_scale.pack(padx=20, pady=4)

        button_frame = tk.Frame(root)
        button_frame.pack(pady=(2, 14))
        tk.Button(
            button_frame,
            text="정상 풍속 (2.5 m/s)",
            command=lambda: self.set_wind_speed(2.5),
        ).pack(side=tk.LEFT, padx=6)
        tk.Button(
            button_frame,
            text="강풍 (6.5 m/s)",
            command=lambda: self.set_wind_speed(6.5),
        ).pack(side=tk.LEFT, padx=6)

        self.update_display(0.0)

    def on_wind_changed(self, value: str) -> None:
        """Update the controller immediately when the slider moves."""
        self.update_display(float(value))

    def set_wind_speed(self, wind_speed: float) -> None:
        """Set a preset wind speed and refresh the controller and display."""
        self.wind_scale.set(wind_speed)
        self.update_display(wind_speed)

    def update_display(self, wind_speed: float) -> None:
        """Refresh status text and redraw the AC and its louver."""
        self.controller.update_wind_speed(wind_speed)
        status = self.controller.get_status()
        is_closed = status["louver_angle"] == 0

        self.wind_label.config(
            text=f"현재 풍속: {status['wind_speed']:.1f} m/s"
        )
        if is_closed:
            self.status_label.config(
                text=f"루버 상태: {status['louver_state']} "
                f"({status['louver_angle']}도)",
                fg="#c0392b",
            )
        else:
            self.status_label.config(
                text=f"루버 상태: {status['louver_state']} "
                f"({status['louver_angle']}도)",
                fg="#16834a",
            )

        self.draw_air_conditioner(is_closed)

    def draw_air_conditioner(self, is_closed: bool) -> None:
        """Draw a simple AC unit; vent color and airflow show louver state."""
        canvas = self.canvas
        canvas.delete("all")

        # 에어컨 본체와 표시창
        canvas.create_rectangle(
            55, 42, 445, 222, fill="#ffffff", outline="#64748b", width=3
        )
        canvas.create_rectangle(
            78, 61, 151, 77, fill="#dce5ed", outline="#aab7c4"
        )
        canvas.create_text(
            114, 69, text="AIR CONDITIONER", fill="#526170", font=("Arial", 7)
        )
        canvas.create_oval(416, 58, 428, 70, fill="#6abf7b", outline="")

        # 루버 영역: 닫힘은 붉은색, 열림은 초록색으로 표시
        vent_fill = "#f8d7d4" if is_closed else "#d9f0e2"
        vent_line = "#c0392b" if is_closed else "#16834a"
        canvas.create_rectangle(
            105, 112, 395, 193, fill=vent_fill, outline="#8b98a5", width=2
        )
        for y in range(124, 188, 12):
            canvas.create_line(
                116, y, 384, y,
                fill=vent_line,
                width=4 if is_closed else 2,
            )

        if not is_closed:
            # 열린 상태에서만 바람 흐름 화살표를 표시합니다.
            for y in (135, 153, 171):
                canvas.create_line(
                    398, y, 445, y,
                    fill="#3286c8",
                    width=2,
                    arrow=tk.LAST,
                )
            canvas.create_text(
                420, 204, text="바람 나오는 중", fill="#3286c8",
                font=("맑은 고딕", 9),
            )
        else:
            canvas.create_text(
                250, 204, text="강풍 감지 - 바람 차단",
                fill="#c0392b", font=("맑은 고딕", 9, "bold"),
            )


def main() -> None:
    root = tk.Tk()
    ACSimulatorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
