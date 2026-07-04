"""
hci_fusion_keyboard_simulator.py
Simulates multimodal HCI using 3-axis accelerometer (head movement)
and IR blink detection (eye blink confirmation).

Controls:
  ↑ + Space : Move cursor up
  ↓ + Space : Move cursor down
  ← + Space : Move cursor left
  → + Space : Move cursor right
  Space alone : Single click
  Esc : Exit simulation
"""

import time
import pyautogui
import keyboard

# ====== Settings ======
MOVE_STEP = 40         # pixels per movement
DELAY = 0.12           # seconds between checks
pyautogui.FAILSAFE = False
# =======================

print("===========================================")
print(" HCI Fusion Prototype Simulator (Accelerometer + IR Blink)")
print("-------------------------------------------")
print("↑ + Space : Move Up")
print("↓ + Space : Move Down")
print("← + Space : Move Left")
print("→ + Space : Move Right")
print("Space     : Single Click (Blink only)")
print("ESC       : Exit Simulation")
print("===========================================\n")

try:
    while True:
        direction = "NEUTRAL"
        blink = False

        # --- Check for blink (spacebar) ---
        if keyboard.is_pressed('space'):
            blink = True

            # --- Check for simultaneous head direction + blink ---
            if keyboard.is_pressed('up'):
                direction = "UP"
                pyautogui.moveRel(0, -MOVE_STEP, duration=0.05)
                print(f"[{time.strftime('%H:%M:%S')}] Head: {direction} + Blink → Move Up")

            elif keyboard.is_pressed('down'):
                direction = "DOWN"
                pyautogui.moveRel(0, MOVE_STEP, duration=0.05)
                print(f"[{time.strftime('%H:%M:%S')}] Head: {direction} + Blink → Move Down")

            elif keyboard.is_pressed('left'):
                direction = "LEFT"
                pyautogui.moveRel(-MOVE_STEP, 0, duration=0.05)
                print(f"[{time.strftime('%H:%M:%S')}] Head: {direction} + Blink → Move Left")

            elif keyboard.is_pressed('right'):
                direction = "RIGHT"
                pyautogui.moveRel(MOVE_STEP, 0, duration=0.05)
                print(f"[{time.strftime('%H:%M:%S')}] Head: {direction} + Blink → Move Right")

            else:
                # Blink only = Click
                pyautogui.click()
                print(f"[{time.strftime('%H:%M:%S')}] Blink Only → Click")

            # Delay to prevent multiple triggers per blink
            time.sleep(0.3)

        # --- Exit condition ---
        if keyboard.is_pressed('esc'):
            print("\nSimulation stopped. Exiting...")
            break

        time.sleep(DELAY)

except KeyboardInterrupt:
    print("\nSimulation interrupted by user.")