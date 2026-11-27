#pseaker.py
import pygame
from evdev import ecodes

pygame.mixer.init()

sound_rb = pygame.mixer.Sound("/home/user/Documents/sound/self-destruct.wav")
sound_lb = pygame.mixer.Sound("/home/user/Documents/sound/Heartsteel.wav")

def handle_sound_event(event):
    if event.type == ecodes.EV_KEY:
        print(f"EVENT: type={event.type}, code={event.code}, value={event.value}")
        if event.code == 309 and event.value == 1:
            print("rb play self-destruct")
            sound_rb.play()
        elif event.code == 308 and event.value == 1:
            print("lb play heartsteel")
            sound_lb.play()
