import cv2
import mediapipe as mp
import numpy as np
import random
import math

# -------- MediaPipe --------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=2)

# 🔥 Important for Windows camera fix
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

particles = []
electric_mode = False

# -------- Star Field --------
stars = [(random.randint(0,640), random.randint(0,480)) for _ in range(150)]

# -------- Particle Class --------
class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = random.randint(2, 4)

        # Fire colors
        self.color = random.choice([
            (0, 0, 255),     # Red
            (0, 140, 255),   # Orange
            (0, 255, 255)    # Yellow
        ])

        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(1, 3)

        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed
        self.life = 40

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= 1

    def draw(self, frame):
        if self.life > 0:
            cv2.circle(frame,
                       (int(self.x), int(self.y)),
                       self.size,
                       self.color,
                       -1)

# -------- Main Loop --------
while True:
    ret, frame = cap.read()

    if not ret:
        print("Camera not detected")
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    # Black galaxy background
    display = np.zeros((h, w, 3), dtype=np.uint8)

    # Draw stars
    for star in stars:
        cv2.circle(display, star, 1, (255, 255, 255), -1)

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            x = int(hand.landmark[8].x * w)
            y = int(hand.landmark[8].y * h)

            # Fire particles
            for _ in range(4):
                particles.append(Particle(x, y))

            # Electric mode
            if electric_mode:
                cv2.line(display,
                         (w//2, h//2),
                         (x, y),
                         (255, 255, 0),
                         1)

    # Update particles
    for p in particles[:]:
        p.update()
        p.draw(display)
        if p.life <= 0:
            particles.remove(p)

    cv2.putText(display,
                "Galaxy Mode | E=Electric | ESC=Exit",
                (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2)

    cv2.imshow("Galaxy Fire Mode", display)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('e'):
        electric_mode = not electric_mode

    if key == 27:
        break

cap.release()
cv2.destroyAllWindows()