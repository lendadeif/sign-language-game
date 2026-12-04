import cv2
import numpy as np
import mediapipe as mp
import pickle
import time
import serial
import random
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import threading
import tkinter as tk
from tkinter import ttk

global ok, predicted_letter, expected_letter, stop_event, frame_rgb, frame_update_stop
ok = False
frame_update_stop = threading.Event()


# class TrainingApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Hand Gesture Training")
#         self.root.geometry("1500x800")
#         self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
#         self.root.resizable(False, False)
#         # self.correct_label = tk.Label(
#         #     self.root, text="Correct", fg="green", font=("Helvetica", 16))
#         # self.incorrect_label = tk.Label(
#         #     self.root, text="Incorrect", fg="red", font=("Helvetica", 16))
#         # Start with welcome page
#         self.background_image = Image.open("background3.webp")
#         self.background_photo = ImageTk.PhotoImage(self.background_image)
#         self.background_label = tk.Label(self.root, image=self.background_photo)
#         self.background_label.place(x=0, y=0, relwidth=1, relheight=1)
#         # Start with welcome page
#         self.show_welcome_page()

#     def show_welcome_page(self):
#         # Clear current window
#         for widget in self.root.winfo_children():
#             widget.destroy()
#         self.background_label = tk.Label(self.root, image=self.background_photo)
#         self.background_label.place(x=0, y=0, relwidth=1, relheight=1)
#         self.background_label.lower()
#         # Welcome message
#         welcome_label = tk.Label(self.root,
#                                 text="Welcome to training mode\nIn this mode you will learn the hand gestures so you can play the game",
#                                 font=("Arial", 14), pady=20)
#         welcome_label.pack(pady=50)

#         # Next button
#         next_button = tk.Button(self.root, text="Next", command=self.show_letters_page,
#                                 font=("Arial", 12), width=15)
#         next_button.pack(pady=20)

#     def show_letters_page(self):
#         global frame_update_stop
#         frame_update_stop.set()

#         # Clear current window
#         global ok
#         ok = True

#         for widget in self.root.winfo_children():
#             widget.destroy()

#         # Choose letter text
#         choose_label = tk.Label(self.root, text="Choose the letter you want to learn",
#                                 font=("Arial", 14))
#         choose_label.pack(pady=20)

#         # Frame for letter buttons
#         button_frame = tk.Frame(self.root)
#         button_frame.pack(pady=20)

#         # Create a style for the buttons
#         style = ttk.Style()
#         style.configure("TButton",
#                         font=("Arial", 12),
#                         width=4,
#                         padding=5,
#                         relief="raised")

#         style.map("TButton",
#                   background=[('active', '#d9d9d9')],
#                   relief=[('pressed', 'sunken')])

#         # Create buttons with shadows
#         for i in range(26):
#             letter = chr(65 + i)  # A-Z
#             button = ttk.Button(button_frame, text=letter,
#                                 command=lambda l=letter: self.show_gesture_page(
#                                     l),
#                                 style="TButton")
#             button.grid(row=i//7, column=i % 7, padx=5, pady=5)

#     def show_gesture_page(self, letter):
#         # Clear current window
#         global ok, expected_letter, frame_rgb, frame_update_stop, checked
#         frame_update_stop.clear()
#         expected_letter = letter
#         checked = False
#         send_to_arduino(f"TRAIN:LETTER:{letter}")
#         ok = False
#         for widget in self.root.winfo_children():
#             widget.destroy()

#         # Load and display image
#         try:
#             # Assuming images are named a.png, b.png, etc.
#             image_path = os.path.join(os.path.dirname(
#                 __file__), 'images', f"{letter.upper()}.jpeg")
#             image = Image.open(image_path)
#             image = image.resize((550, 600))  # Resize image if needed
#             photo = ImageTk.PhotoImage(image)
#             cv_photo = Image.fromarray(frame_rgb)
#             # cv_photo = cv_photo.resize((400, 400))
#             cv_photo = ImageTk.PhotoImage(image=cv_photo)
#             image_label = tk.Label(self.root, image=photo)
#             cv_photo_label = tk.Label(self.root, image=cv_photo)
#             image_label.image = photo  # Keep a reference
#             cv_photo_label.image = cv_photo
#             image_label.grid(row=1, column=0, padx=50, pady=5)
#             cv_photo_label.grid(row=1, column=1, padx=50, pady=5)

#         except:
#             # Assuming images are named a.png, b.png, etc.
#             image_path_jpeg = os.path.join(os.path.dirname(
#                 __file__), 'images', f"{letter.upper()}.jpeg")
#             image_path_png = os.path.join(os.path.dirname(
#                 __file__), 'images', f"{letter.upper()}.png")

#             if os.path.exists(image_path_jpeg):
#                 image_path = image_path_jpeg
#             elif os.path.exists(image_path_png):
#                 image_path = image_path_png
#             else:
#                 print(f"File not found: {image_path_jpeg} or {image_path_png}")
#                 return

#             image = Image.open(image_path)
#             image = image.resize((550, 600))  # Resize image if needed
#             photo = ImageTk.PhotoImage(image)
#             cv_photo = Image.fromarray(frame_rgb)
#             # cv_photo = cv_photo.resize((400, 400))
#             cv_photo = ImageTk.PhotoImage(image=cv_photo)
#             image_label = tk.Label(self.root, image=photo)
#             cv_photo_label = tk.Label(self.root, image=cv_photo)
#             image_label.image = photo  # Keep a reference
#             cv_photo_label.image = cv_photo
#             image_label.grid(row=1, column=0, padx=50, pady=5)
#             cv_photo_label.grid(row=1, column=1, padx=50, pady=5)

#         # Create a style for the labels and buttons
#         style = ttk.Style()
#         style.configure("TLabel",
#                         font=("Arial", 12),
#                         padding=10)
#         style.configure("TButton",
#                         font=("Arial", 12),
#                         padding=5,
#                         relief="raised")
#         style.map("TButton",
#                 background=[('active', '#d9d9d9')],
#                 relief=[('pressed', 'sunken')])

#         # Update the instruction label and back button to use ttk
#         instruction_label = ttk.Label(self.root,
#                                     text="Look at the camera and do the following gesture",
#                                     style="TLabel")
#         instruction_label.grid(row=0, column=0, columnspan=2, pady=20, padx=20)

#         back_button = ttk.Button(self.root, text="Back to Letters",
#                                 command=self.show_letters_page,
#                                 style="TButton")
#         back_button.grid(row=7, column=0, columnspan=5, pady=20, padx=50)

#         def update_frame():
#             global frame_update_stop
#             while True:
#                 time.sleep(0.001)
#                 if frame_update_stop.is_set():
#                     return
#                 cv_photo = Image.fromarray(frame_rgb)
#                 cv_photo = cv_photo.resize((550, 600))
#                 cv_photo = ImageTk.PhotoImage(image=cv_photo)
#                 cv_photo_label.configure(image=cv_photo)
#                 cv_photo_label.image = cv_photo
#                 self.root.update_idletasks()

#         # Start a thread to update the frame
#         update_thread = threading.Thread(target=update_frame)
#         update_thread.start()

#         # def check_letter():
#         #     global ok, predicted_letter, stop_event
#         #     while True:
#         #         time.sleep(0.001)
#         #         if predicted_letter == letter:
#         #             correct_label.grid(
#         #                 row=2, column=0, columnspan=2, pady=10, padx=20)
#         #             return

#         #         if ok:
#         #             ok = False
#         #             return

#         #         if stop_event.is_set():
#         #             return

#         # # Start a thread to check if the gesture is correct
#         # check_thread = threading.Thread(target=check_letter)
#         # check_thread.start()

#     def on_closing(self):
#         global stop_event
#         stop_event.set()  # Set the stop event
#         frame_update_stop.set()
#         self.root.destroy()    # Close the Tkinter window

# # Create and run the application


# def start_GUI():
#     global stop_event
#     root = tk.Tk()
#     app = TrainingApp(root)
#     if stop_event.is_set():
#         return
#     root.mainloop()

class TrainingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hand Gesture Training")
        self.root.geometry("1500x800")
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.resizable(False, False)

        self.background_image = Image.open("background3.webp")
        self.background_photo = ImageTk.PhotoImage(self.background_image)
        self.background_label = tk.Label(self.root, image=self.background_photo)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.show_welcome_page()
    

    def show_welcome_page(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.background_label = tk.Label(self.root, image=self.background_photo)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)
        self.background_label.lower()

        welcome_label = tk.Label(
            self.root,
            text="Welcome to training mode\nIn this mode you will learn the hand gestures so you can play the game",
            font=("Comic Sans MS", 20),
            fg="#6D597A",
            bg="#F7E1D7",
            pady=20
        )
        welcome_label.pack(pady=60)

        next_button = tk.Button(
            self.root,
            text="Next",
            command=self.show_letters_page,
            font=("Comic Sans MS", 16, "bold"),
            width=20,
            height=2,
            bg="#A9DEF9",
            fg="#333",
            relief="flat",
            bd=0,
            highlightthickness=0
        )
        next_button.pack(pady=20)
        next_button.configure(highlightbackground="#A9DEF9", highlightcolor="#A9DEF9")
        next_button.bind("<Enter>", lambda e: next_button.config(bg="#E4C1F9"))
        next_button.bind("<Leave>", lambda e: next_button.config(bg="#A9DEF9"))
        restart_button=next_button = tk.Button(
            self.root,
            text="Restart Game",
            command=self.show_letters_page,
            font=("Comic Sans MS", 16, "bold"),
            width=20,
            height=2,
            bg="#A9DEF9",
            fg="#333",
            relief="flat",
            bd=0,
            highlightthickness=0
        )
    def show_letters_page(self):
        global frame_update_stop
        frame_update_stop.set()
        global ok
        ok = True

        for widget in self.root.winfo_children():
            widget.destroy()

        choose_label = tk.Label(self.root, text="Choose the letter you want to learn",
                                font=("Comic Sans MS", 20), fg="#355070", bg="#F7E1D7")
        choose_label.pack(pady=30)

        button_frame = tk.Frame(self.root, bg="#F7E1D7")
        button_frame.pack(pady=30)

        style = ttk.Style()
        style.configure("Rounded.TButton",
                        font=("Comic Sans MS", 16, "bold"),
                        width=6,
                        padding=20,
                        relief="flat",
                        borderwidth=0,
                        background="#B5EAD7",
                        foreground="#333"
                        )

        for i in range(26):
            letter = chr(65 + i)
            button = ttk.Button(button_frame, text=letter,
                                command=lambda l=letter: self.show_gesture_page(l),
                                style="Rounded.TButton")
            button.grid(row=i//6, column=i % 6, padx=25, pady=25)

    def show_gesture_page(self, letter):
        global ok, expected_letter, frame_rgb, frame_update_stop, checked
        frame_update_stop.clear()
        expected_letter = letter
        checked = False
        send_to_arduino(f"TRAIN:LETTER:{letter}")
        ok = False

        for widget in self.root.winfo_children():
            widget.destroy()

        try:
            image_path = os.path.join(os.path.dirname(__file__), 'images', f"{letter.upper()}.jpeg")
            image = Image.open(image_path)
            image = image.resize((550, 600))
            photo = ImageTk.PhotoImage(image)
            cv_photo = Image.fromarray(frame_rgb)
            cv_photo = ImageTk.PhotoImage(image=cv_photo)
            image_label = tk.Label(self.root, image=photo)
            cv_photo_label = tk.Label(self.root, image=cv_photo)
            image_label.image = photo
            cv_photo_label.image = cv_photo
            image_label.grid(row=1, column=0, padx=50, pady=5)
            cv_photo_label.grid(row=1, column=1, padx=50, pady=5)

        except:
            image_path_jpeg = os.path.join(os.path.dirname(__file__), 'images', f"{letter.upper()}.jpeg")
            image_path_png = os.path.join(os.path.dirname(__file__), 'images', f"{letter.upper()}.png")

            if os.path.exists(image_path_jpeg):
                image_path = image_path_jpeg
            elif os.path.exists(image_path_png):
                image_path = image_path_png
            else:
                print(f"File not found: {image_path_jpeg} or {image_path_png}")
                return

            image = Image.open(image_path)
            image = image.resize((550, 600))
            photo = ImageTk.PhotoImage(image)
            cv_photo = Image.fromarray(frame_rgb)
            cv_photo = ImageTk.PhotoImage(image=cv_photo)
            image_label = tk.Label(self.root, image=photo)
            cv_photo_label = tk.Label(self.root, image=cv_photo)
            image_label.image = photo
            cv_photo_label.image = cv_photo
            image_label.grid(row=1, column=0, padx=50, pady=5)
            cv_photo_label.grid(row=1, column=1, padx=50, pady=5)

        instruction_label = tk.Label(self.root,
                                     text="Look at the camera and do the following gesture",
                                     font=("Comic Sans MS", 18), fg="#6D597A", bg="#F7E1D7")
        instruction_label.grid(row=0, column=0, columnspan=2, pady=20, padx=20)

        back_button = tk.Button(self.root, text="Back to Letters",
                                command=self.show_letters_page,
                                font=("Comic Sans MS", 14),
                                bg="#FFDAC1",
                                fg="#333",
                                width=20,
                                height=2,
                                relief="flat",
                                bd=0,
                                highlightthickness=0)
        back_button.grid(row=7, column=0, columnspan=5, pady=20, padx=50)
        back_button.bind("<Enter>", lambda e: back_button.config(bg="#E2F0CB"))
        back_button.bind("<Leave>", lambda e: back_button.config(bg="#FFDAC1"))
        
        
        def update_frame():
            global frame_update_stop
            while True:
                time.sleep(0.001)
                if frame_update_stop.is_set():
                    return
                cv_photo = Image.fromarray(frame_rgb)
                cv_photo = cv_photo.resize((550, 600))
                cv_photo = ImageTk.PhotoImage(image=cv_photo)
                cv_photo_label.configure(image=cv_photo)
                cv_photo_label.image = cv_photo
                self.root.update_idletasks()

        update_thread = threading.Thread(target=update_frame)
        update_thread.start()

    def on_closing(self):
        global stop_event
        stop_event.set()
        frame_update_stop.set()
        self.root.destroy()

def start_GUI():
    global stop_event
    root = tk.Tk()
    app = TrainingApp(root)
    if stop_event.is_set():
        return
    root.mainloop()
"""
####################################################################
#######################COMPUTER VISION CODE#########################
####################################################################

"""
arduino = serial.Serial('COM3', 9600, timeout=0.1)
time.sleep(2)


def send_to_arduino(msg):

    # print(f"Sending to Arduino: {msg}")
    arduino.write(msg.encode('utf-8'))

    arduino.write(b'\n')


def receive_from_arduino():

    while arduino.in_waiting == 0:
        pass
    msg = arduino.readline().decode('utf-8').strip()
    # print(f"Received from Arduino: {msg}")
    return msg


with open('model2.p', 'rb') as file:
    model_dict = pickle.load(file)

model = model_dict['model']

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles
hands = mp_hands.Hands()

cap = cv2.VideoCapture(0)

labels_dict = {
    0: "A", 1: "B", 2: "C", 3: "D", 4: "E", 5: "F", 6: "G", 7: "H", 8: "I", 9: "J",
    10: "K", 11: "L", 12: "M", 13: "N", 14: "P", 15: "Q", 16: "R", 17: "S",
    18: "T", 19: "U", 20: "V", 21: "W", 22: "X", 23: "Y", 24: "Z", 35: " ", 36: "O"
}

random_words = ["LENDA", "SIGN", "ARDUINO", "CODE", "GAME","LOGIC"]

def initialize_game():

    global stop_event
    print("Waiting for mode selection from Arduino...")
    mode = ""
    mode = receive_from_arduino()
    print(f"Mode selected: {mode}")

    global current_word
    current_word = random.choice(random_words)
    progress = ""
    send_to_arduino(f"MODE:{mode.upper()}")
    if mode == "game":
        send_to_arduino(f"W:{current_word}")
        # global stop_event
        # stop_event = threading.Event()
        # threading.Thread(target=start_GUI).start()
        game_mode()
    else:
        # global expected_letter
        # expected_letter = random.choice(list(labels_dict.values()))
        # send_to_arduino(f"TRAIN:LETTER:{expected_letter}")
        # global stop_event
        stop_event = threading.Event()
        threading.Thread(target=start_GUI).start()
        training_mode()

    return mode, current_word, progress, ""


def training_mode():

    global predicted_letter, expected_letter, frame_rgb, stop_event, checked
    checked = False
    expected_letter = ""
    last_capture_time = time.time()
    capture_interval = 4
    challenge_duration = 50
    challenge_start_time = time.time()
    predicted_letter = "Unknown"
    while True:

        if stop_event.is_set():
            break

        data_aux = []
        x_ = []
        y_ = []
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        H, W, _ = frame.shape
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(frame_rgb)
        current_time = time.time()

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(
                    frame, hand_landmarks, mp_hands.HAND_CONNECTIONS,
                    mp_drawing_styles.get_default_hand_landmarks_style(),
                    mp_drawing_styles.get_default_hand_connections_style()
                )

                for i in range(len(hand_landmarks.landmark)):
                    x = hand_landmarks.landmark[i].x
                    y = hand_landmarks.landmark[i].y
                    x_.append(x)
                    y_.append(y)

                for i in range(len(hand_landmarks.landmark)):
                    x = hand_landmarks.landmark[i].x
                    y = hand_landmarks.landmark[i].y
                    data_aux.append(x - min(x_))
                    data_aux.append(y - min(y_))

                if len(data_aux) > 42:
                    data_aux = data_aux[:42]
                elif len(data_aux) < 42:
                    data_aux.extend([0] * (42 - len(data_aux)))

                prediction = model.predict([np.asarray(data_aux)])
                if prediction[0] == 'o':
                    predicted_letter = 'O'
                else:
                    predicted_letter = labels_dict.get(
                        int(prediction[0]), "Unknown")

                if current_time - last_capture_time >= capture_interval:
                    if predicted_letter == expected_letter:
                        send_to_arduino("TRAIN:CORRECT")
                        print(f"Expected letter: {expected_letter}")
                        # expected_letter = ""
                        # predicted_letter = ""
                        checked = True
                        challenge_start_time = time.time()
                    elif not checked:
                        send_to_arduino("TRAIN:INCORRECT")
                        pass

                    last_capture_time = current_time
        cv2.putText(frame, f"Mode: Training {predicted_letter}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

        if arduino.in_waiting > 0:
            mode = receive_from_arduino()
            print(f"Mode selected: {mode}")

            if mode == "training":
                if predicted_letter == expected_letter:
                    send_to_arduino("TRAIN:CORRECT")
                    expected_letter = random.choice(
                        list(labels_dict.values()))

                    send_to_arduino(f"TRAIN:LETTER:{expected_letter}")
                    challenge_start_time = time.time()
                else:
                    send_to_arduino("TRAIN:INCORRECT")
                last_capture_time = current_time

    cap.release()
    cv2.destroyAllWindows()


def game_mode(event=None):

    global predicted_letter, current_word

    # mode, current_word, progress, expected_letter = initialize_game()
    mode = "game"
    progress = ""
    # current_word = random.choice(random_words)
    # send_to_arduino(f"W:{current_word}")

    last_capture_time = time.time()
    capture_interval = 4
    challenge_duration = 50
    challenge_start_time = time.time()
    predicted_letter = ""
    while True:

        data_aux = []
        x_ = []
        y_ = []
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        H, W, _ = frame.shape
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(frame_rgb)
        current_time = time.time()

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # mp_drawing.draw_landmarks(
                #     frame, hand_landmarks, mp_hands.HAND_CONNECTIONS,
                #     mp_drawing_styles.get_default_hand_landmarks_style(),
                #     mp_drawing_styles.get_default_hand_connections_style()
                # )

                for i in range(len(hand_landmarks.landmark)):
                    x = hand_landmarks.landmark[i].x
                    y = hand_landmarks.landmark[i].y
                    x_.append(x)
                    y_.append(y)

                for i in range(len(hand_landmarks.landmark)):
                    x = hand_landmarks.landmark[i].x
                    y = hand_landmarks.landmark[i].y
                    data_aux.append(x - min(x_))
                    data_aux.append(y - min(y_))

                if len(data_aux) > 42:
                    data_aux = data_aux[:42]
                elif len(data_aux) < 42:
                    data_aux.extend([0] * (42 - len(data_aux)))

                prediction = model.predict([np.asarray(data_aux)])
                if prediction[0] == 'o':
                    predicted_letter = 'O'
                else:
                    predicted_letter = labels_dict.get(
                        int(prediction[0]), "Unknown")

                if current_time - last_capture_time >= capture_interval:
                    if mode == "game":
                        if predicted_letter and predicted_letter != "Unknown":
                            if len(progress) < len(current_word) and predicted_letter == current_word[len(progress)]:
                                progress += predicted_letter
                                send_to_arduino(f"G:{progress}")
                                send_to_arduino("GREEN")
                            else:
                                send_to_arduino("X:")
                                pass

                            last_capture_time = current_time

                        if progress == current_word:
                            send_to_arduino("WIN")
                            time.sleep(2)
                            current_word = random.choice(random_words)
                            progress = ""
                            send_to_arduino(f"W:{current_word}")
                            challenge_start_time = time.time()

        if (current_time - challenge_start_time) > challenge_duration:
            print("Time's up! You lost the challenge.")
            send_to_arduino("LOSE")
            send_to_arduino("RESTART")
            challenge_start_time = time.time()

            # time.sleep(4)
            # cap.release()
            cv2.destroyAllWindows()
            return

            
        cv2.imshow('Sign Language Game', frame)
        key = cv2.waitKey(1) & 0xFF
        # if key == ord('q'):
        #     break

    cap.release()
    cv2.destroyAllWindows()


while True:
    initialize_game()
