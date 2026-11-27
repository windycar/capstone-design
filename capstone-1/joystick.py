#joystick.py
from evdev import InputDevice, list_devices

def find_gamepad(keywords=None):
    if keywords is None:
        keywords = ["8BitDo", "joystick", "gamepad"]
    keywords = [k.lower() for k in keywords]
    devices = [InputDevice(path) for path in list_devices()]
    for js in devices:
        name_lower = js.name.lower()
        if any(keyword in name_lower for keyword in keywords):
            print(f"Matched device: {js.name} at {js.path}")
            print("/////Joystick CONNECTED/////")
            return InputDevice(js.path)
    print("No matching gamepad found.")
    return None
