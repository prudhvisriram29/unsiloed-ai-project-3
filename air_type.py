"""
AirType IG-Pro v5.5: Kinetic Reels Engine (AUTO-REPAIR EDITION)
--------------------------------------------------------------
This version automatically detects and fixes "MediaPipe" errors.

IF YOU SEE ERRORS:
1. Ensure your file is NOT named 'mediapipe.py' (rename it to 'air_type.py')
2. Just run this script; it will try to fix its own environment.
"""

import os
import sys
import subprocess
import time

def repair_environment():
    print("\n" + "!"*60)
    print("CRITICAL ERROR DETECTED: MediaPipe is broken or shadowed.")
    print("Attempting AUTO-REPAIR now...")
    print("!"*60 + "\n")
    
    # Check for shadowing file
    if os.path.exists("mediapipe.py"):
        print("[!] DANGER: You have a file named 'mediapipe.py' in this folder.")
        print("[!] This is PREVENTING the script from working.")
        print("[!] Please RENAME 'mediapipe.py' to something else and try again.")
        return False

    try:
        print("[*] Step 1: Cleaning environment...")
        subprocess.check_call([sys.executable, "-m", "pip", "uninstall", "mediapipe", "-y"])
        print("[*] Step 2: Reinstalling correct versions...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "mediapipe", "opencv-python", "pyautogui", "numpy"])
        print("\n[SUCCESS] Environment repaired. Please RE-RUN the script now.")
        return True
    except Exception as e:
        print(f"[ERROR] Auto-repair failed: {e}")
        print("Please run this command manually: pip install --upgrade mediapipe")
        return False

# Attempt Imports
try:
    import cv2
    import numpy as np
    import pyautogui
    import webbrowser
    import platform
    import mediapipe as mp
    # Direct access to fix the solution error
    mp_hands = mp.solutions.hands
    mp_drawing = mp.solutions.drawing_utils
except (AttributeError, ImportError, ModuleNotFoundError):
    if repair_environment():
        sys.exit(0)
    else:
        sys.exit(1)

class ReelsConfig:
    FLICK_SENSITIVITY = 1.3
    SCROLL_COOLDOWN = 0.8
    HEART_SENSITIVITY = 0.08
    TARGET_URL = "https://www.instagram.com/reels/"

def open_in_chrome(url):
    print(">>> [SYSTEM] Targeting Google Chrome...")
    system = platform.system()
    if system == "Windows":
        paths = [
            "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
            "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
            os.path.expandvars("%LocalAppData%\\Google\\Chrome\\Application\\chrome.exe")
        ]
        for path in paths:
            if os.path.exists(path):
                subprocess.Popen([path, url])
                return True
    elif system == "Darwin": # macOS
        subprocess.Popen(["open", "-a", "Google Chrome", url])
        return True
    webbrowser.open(url)

class KineticEngine:
    def __init__(self):
        self.hands = mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        self.prev_y = 0.5
        self.prev_time = time.time()
        self.last_action = 0
        self.focused = False

    def detect_heart(self, results):
        if not results.multi_hand_landmarks or len(results.multi_hand_landmarks) < 2:
            return False
        h1 = results.multi_hand_landmarks[0].landmark
        h2 = results.multi_hand_landmarks[1].landmark
        d_idx = np.hypot(h1[8].x - h2[8].x, h1[8].y - h2[8].y)
        d_thb = np.hypot(h1[4].x - h2[4].x, h1[4].y - h2[4].y)
        return d_idx < ReelsConfig.HEART_SENSITIVITY and d_thb < ReelsConfig.HEART_SENSITIVITY

    def process(self, frame):
        now = time.time()
        dt = (now - self.prev_time) + 1e-6
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb)
        
        if results.multi_hand_landmarks:
            if self.detect_heart(results):
                if now - self.last_action > 2.0:
                    sw, sh = pyautogui.size()
                    pyautogui.doubleClick(sw // 2, sh // 2)
                    self.last_action = now
                    print("[BRIDGE] ❤️ INSTA-LIKE TRIGGERED")

            hand = results.multi_hand_landmarks[0].landmark
            curr_y = hand[8].y
            velocity = (curr_y - self.prev_y) / dt

            if now - self.last_action > ReelsConfig.SCROLL_COOLDOWN:
                if velocity < -ReelsConfig.FLICK_SENSITIVITY:
                    if not self.focused:
                        pyautogui.click() # Focus Chrome
                        self.focused = True
                    pyautogui.press('down')
                    self.last_action = now
                    print("[BRIDGE] NEXT REEL ↓")
                elif velocity > ReelsConfig.FLICK_SENSITIVITY:
                    pyautogui.press('up')
                    self.last_action = now
                    print("[BRIDGE] PREV REEL ↑")

            self.prev_y = curr_y
        self.prev_time = now

def main():
    print("\n" + "="*40)
    print("  AIRTYPE SYSTEM BRIDGE v5.5")
    print("="*40)
    
    open_in_chrome(ReelsConfig.TARGET_URL)
    
    cap = cv2.VideoCapture(0)
    engine = KineticEngine()
    
    print("\n[BRIDGE STATUS: CONNECTED]")
    print("Ready to control Google Chrome. ESC to quit.\n")
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret: break
        frame = cv2.flip(frame, 1)
        engine.process(frame)
        
        cv2.putText(frame, "BRIDGE ACTIVE - AIRTYPE v5.5", (20, 40), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.imshow('AirType Bridge Console', frame)
        if cv2.waitKey(5) & 0xFF == 27: break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
