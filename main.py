import cv2
from cvzone.HandTrackingModule import HandDetector
import time
from text_utils import get_suggestions
from auto_correct import correct_text

caps_lock = True
start_time = time.time()

class Button:
    def __init__(self, pos, text, size=(55, 55)):
        self.pos = pos
        self.text = text
        self.size = size

button_list = []

# Number Row
for j, key in enumerate(["1","2","3","4","5","6","7","8","9","0"]):
    button_list.append(Button((30 + j * 60, 20), key))

# QWERTY Row
for j, key in enumerate(["Q","W","E","R","T","Y","U","I","O","P"]):
    button_list.append(Button((30 + j * 60, 85), key))

# ASDF Row
for j, key in enumerate(["A","S","D","F","G","H","J","K","L"]):
    button_list.append(Button((60 + j * 60, 150), key))

# ZXCV Row
for j, key in enumerate(["Z","X","C","V","B","N","M"]):
    button_list.append(Button((120 + j * 60, 215), key))

# Special Keys Row 1
button_list.append(Button((30, 280), "SPACE", (220, 50)))
button_list.append(Button((280, 280), "BACK", (120, 50)))
button_list.append(Button((430, 280), "ENTER", (120, 50)))

# Special Keys Row 2
button_list.append(Button((30, 340), "AI FIX", (150, 50)))
button_list.append(Button((210, 340), "CLEAR", (150, 50)))
button_list.append(Button((390, 340), "CAPS", (140, 50)))


def draw_keyboard(img, buttons, active_key=None):
    overlay = img.copy()

    for button in buttons:
        x, y = button.pos
        w, h = button.size

        color = (0, 255, 0) if button.text == active_key else (255, 0, 255)

        cv2.rectangle(overlay, (x, y), (x + w, y + h), (50, 50, 50), cv2.FILLED)
        cv2.rectangle(overlay, (x, y), (x + w, y + h), color, 2)

        if button.text in ["SPACE", "BACK", "ENTER", "AI FIX", "CLEAR", "CAPS"]:
            tx = x + 10
            scale = 0.6
        else:
            tx = x + 15
            scale = 0.8

        cv2.putText(overlay, button.text, (tx, y + 35),
                    cv2.FONT_HERSHEY_SIMPLEX, scale, (255, 255, 255), 2)

    cv2.addWeighted(overlay, 0.5, img, 0.5, 0, img)
    return img


detector = HandDetector(detectionCon=0.7, maxHands=1)

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

typed_text = ""
last_press_time = 0
cooldown = 0.35
pinch_triggered = False

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    hands, frame = detector.findHands(frame)
    active_key = None

    if hands:
        hand = hands[0]
        lm_list = hand["lmList"]
        index_tip = lm_list[8][:2]

        length, info, frame = detector.findDistance(
            lm_list[8][:2], lm_list[4][:2], frame
        )

        cv2.putText(frame, f"Pinch: {int(length)}", (1100, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

        is_pinching = length < 25

        for button in button_list:
            x, y = button.pos
            w, h = button.size

            if x < index_tip[0] < x + w and y < index_tip[1] < y + h:
                active_key = button.text
                current_time = time.time()

                if is_pinching and not pinch_triggered and current_time - last_press_time > cooldown:
                    pinch_triggered = True
                    last_press_time = current_time

                    if button.text == "BACK":
                        typed_text = typed_text[:-1]
                    elif button.text == "SPACE":
                        typed_text += " "
                    elif button.text == "ENTER":
                        typed_text += "\n"
                    elif button.text == "AI FIX":
                        typed_text = correct_text(typed_text)
                    elif button.text == "CLEAR":
                        typed_text = ""
                        start_time = time.time()
                    elif button.text == "CAPS":
                        caps_lock = not caps_lock
                    else:
                        if caps_lock:
                            typed_text += button.text.upper()
                        else:
                            typed_text += button.text.lower()

        if not is_pinching:
            pinch_triggered = False

    # Word suggestions
    current_word = typed_text.split()[-1] if typed_text.strip() else ""
    suggestions = get_suggestions(current_word)

    frame = draw_keyboard(frame, button_list, active_key)

    # Draw suggestions between keyboard and text box
    for i, word in enumerate(suggestions):
        x = 30 + i * 200
        y = 395
    
        # Check if finger is hovering over suggestion
        is_hovering = False
        if hands:
            ix, iy = index_tip
            if x < ix < x + 170 and y < iy < y + 45:
                is_hovering = True
                active_key = f"SUGGEST_{i}"
                current_time = time.time()
                if is_pinching and not pinch_triggered and current_time - last_press_time > cooldown:
                    pinch_triggered = True
                    last_press_time = current_time
                    # Remove current incomplete word and replace with suggestion
                    words = typed_text.split(" ")
                    words[-1] = word
                    typed_text = " ".join(words) + " "

        box_color = (0, 255, 0) if is_hovering else (0, 200, 0)
        cv2.rectangle(frame, (x, y), (x + 170, y + 45), box_color, 2)
        cv2.putText(frame, word, (x + 10, y + 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    # Typed text display box
    display_text = typed_text[-50:]
    cv2.rectangle(frame, (20, 450), (1260, 510), (30, 30, 30), cv2.FILLED)
    cv2.putText(frame, display_text, (30, 492),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)

    # CAPS indicator
    caps_status = "CAPS: ON" if caps_lock else "CAPS: OFF"
    cv2.putText(frame, caps_status, (1100, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
    

    elapsed_minutes = (time.time() - start_time) / 60

    wpm = (len(typed_text) / 5) / elapsed_minutes if elapsed_minutes > 0 else 0

    cv2.putText(
        frame,
        f"WPM: {wpm:.1f}",
        (1050, 90),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 255),
        2
    )

    cv2.imshow("AI Virtual Keyboard", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()