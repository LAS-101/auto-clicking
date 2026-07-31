from pynput.mouse import Controller, Button
from pynput import keyboard
import threading
import time

mouse = Controller()
holding = False
running = True

def hold_loop():
    while running:
        if holding:
            mouse.press(Button.left)
        time.sleep(0.05)

def on_press(key):
    global holding, running
    try:
        if key == keyboard.Key.f6:
            holding = not holding
            if not holding:
                mouse.release(Button.left)
            print("Holding: ON" if holding else "Holding: OFF")
        elif key == keyboard.Key.esc:
            holding = False
            mouse.release(Button.left)
            running = False
            print("Exiting...")
            return False
    except AttributeError:
        pass

threading.Thread(target=hold_loop, daemon=True).start()

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()