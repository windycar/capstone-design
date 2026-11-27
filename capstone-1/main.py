import threading
import time
import tkinter as tk
from joystick import find_gamepad
from turret import handle_event, turret_control_loop

import camera  # ← camera.py 전체를 불러옴

def key_input(gamepad):
    x_val = 32768
    y_val = 32768
    for event in gamepad.read_loop():
        x_val, y_val = handle_event(event, x_val, y_val)

def gamepad_and_turret_loop():
    gamepad = find_gamepad()
    if gamepad is None:
        print("Gamepad not found")
        exit(1)

    gamepad.grab()

    threading.Thread(target=key_input, args=(gamepad,), daemon=True).start()
    threading.Thread(target=turret_control_loop, daemon=True).start()

def main():
    threading.Thread(target=gamepad_and_turret_loop, daemon=True).start()

    # 여기에서 camera.py 내부의 main()을 직접 호출
    threading.Thread(target=camera.main, daemon=True).start()

    root = tk.Tk()
    root.title("Main Controller")
    label = tk.Label(root, text="System Running: Camera + Turret")
    label.pack(pady=20)
    root.mainloop()

if __name__ == "__main__":
    main()
