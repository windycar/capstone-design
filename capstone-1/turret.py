import time
import threading
import subprocess
import pigpio
from evdev import ecodes
from motor import *
from speaker import handle_sound_event
import atexit
import os

SG90_PIN = 18
MG995_PIN = 24
POS_FILE = "/home/pi/.servo_pos"

def ensure_pigpiod():
    pi = pigpio.pi()
    if not pi.connected:
        subprocess.Popen(['sudo', 'pigpiod'])
        time.sleep(1)
        pi = pigpio.pi()
        if not pi.connected:
            raise RuntimeError("Failed to start pigpiod")
    return pi

pi = ensure_pigpiod()

def save_servo_position(ud, lr):
    with open(POS_FILE, 'w') as f:
        f.write(f"{ud},{lr}")

def load_servo_position():
    if not os.path.exists(POS_FILE):
        return 90, 90
    with open(POS_FILE, 'r') as f:
        try:
            ud, lr = map(int, f.readline().strip().split(','))
            return ud, lr
        except:
            return 90, 90

def set_servo_angle(pin, angle):
    angle = max(0, min(180, angle))
    pulse_width = 500 + (angle / 180.0) * 2000
    pi.set_servo_pulsewidth(pin, pulse_width)

def smooth_move_servo(pin, start_angle, end_angle, duration):
    steps = 40
    delay = duration / steps
    for i in range(steps + 1):
        angle = start_angle + (end_angle - start_angle) * (i / steps)
        set_servo_angle(pin, angle)
        time.sleep(delay)

servo_ud_angle = 180
servo_lr_angle = 90

current_ud_angle, current_lr_angle = load_servo_position()
smooth_move_servo(SG90_PIN, current_ud_angle, servo_ud_angle, 2.0)
smooth_move_servo(MG995_PIN, current_lr_angle, servo_lr_angle, 2.0)

turret_state = {
    "up": False,
    "down": False,
    "left": False,
    "right": False
}

def turret_control_loop():
    global servo_ud_angle, servo_lr_angle
    while True:
        if turret_state["up"]:
            servo_ud_angle = max(0, servo_ud_angle - 2)
            set_servo_angle(SG90_PIN, servo_ud_angle)
        elif turret_state["down"]:
            servo_ud_angle = min(180, servo_ud_angle + 2)
            set_servo_angle(SG90_PIN, servo_ud_angle)

        if turret_state["left"]:
            servo_lr_angle = min(180, servo_lr_angle + 2)
            set_servo_angle(MG995_PIN, servo_lr_angle)
        elif turret_state["right"]:
            servo_lr_angle = max(0, servo_lr_angle - 2)
            set_servo_angle(MG995_PIN, servo_lr_angle)

        time.sleep(0.05)

def handle_event(event, x_val, y_val):
    if event.type == ecodes.EV_ABS:
        if event.code == ecodes.ABS_X:
            x_val = event.value
            if x_val < 32768:
                if y_val < 32768:
                    motor_forward_left()
                elif y_val > 32768:
                    motor_backward_left()
                else:
                    motor_left()
            elif x_val > 32768:
                if y_val < 32768:
                    motor_forward_right()
                elif y_val > 32768:
                    motor_backward_right()
                else:
                    motor_right()
            else:
                motor_off()
        elif event.code == ecodes.ABS_Y:
            y_val = event.value
            if y_val < 32768:
                if x_val < 32768:
                    motor_forward_left()
                elif x_val > 32768:
                    motor_forward_right()
                else:
                    motor_forward()
            elif y_val > 32768:
                if x_val < 32768:
                    motor_backward_left()
                elif x_val > 32768:
                    motor_backward_right()
                else:
                    motor_backward()
            else:
                motor_off()
    elif event.type == ecodes.EV_KEY:
        if event.code == ecodes.BTN_NORTH:
            turret_state["up"] = event.value != 0
        elif event.code == ecodes.BTN_SOUTH:
            turret_state["down"] = event.value != 0
        elif event.code == ecodes.BTN_C:
            turret_state["left"] = event.value != 0
        elif event.code == ecodes.BTN_EAST:
            turret_state["right"] = event.value != 0

    handle_sound_event(event)
    return x_val, y_val

@atexit.register
def cleanup():
    pi.set_servo_pulsewidth(SG90_PIN, 0)
    pi.set_servo_pulsewidth(MG995_PIN, 0)
    save_servo_position(servo_ud_angle, servo_lr_angle)
    pi.stop()
