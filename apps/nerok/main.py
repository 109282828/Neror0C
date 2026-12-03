# /apps/nerok/main.py
import sys
import speech_recognition as sr
import pyttsx3
import threading
import datetime
import os
import subprocess
import random
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QLabel, QPushButton, QHBoxLayout, QTextEdit, QLineEdit)
from PyQt6.QtGui import QIcon, QPixmap
from PyQt6.QtCore import Qt

class NEROK(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("NEROK")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        self.resize(400, 600)
        
        # Настройка движка речи (женский голос)
        self.engine = pyttsx3.init()
        voices = self.engine.getProperty('voices')
        for voice in voices:
            if "female" in voice.name.lower() or "ru" in voice.languages:
                self.engine.setProperty('voice', voice.id)
                break
        self.engine.setProperty('rate', 180)
        
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.is_listening = False

        # Стили (Dark Glassmorphism)
        self.setStyleSheet("""
            QMainWindow { background-color: #0a0514; border: 2px solid #8a2be2; border-radius: 15px; }
            QLabel { color: #ffffff; font-size: 16px; }
            QTextEdit { background-color: #0f081a; color: #ffffff; border: 1px solid #4a1a7a; border-radius: 10px; padding: 10px; }
            QLineEdit { background-color: #140a24; color: #ffffff; border: 1px solid #8a2be2; border-radius: 15px; padding: 10px; }
            QPushButton { background-color: #8a2be2; color: white; border-radius: 15px; padding: 10px; font-weight: bold; }
            QPushButton:hover { background-color: #b06cff; }
        """)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        
        # Аватарка (кидай свою картинку аниме-тянки в icons)
        self.avatar_label = QLabel()
        pixmap = QPixmap("/usr/share/neroos/icons/nerok_avatar.png")
        if not pixmap.isNull():
            self.avatar_label.setPixmap(pixmap.scaled(300, 300, Qt.AspectRatioMode.KeepAspectRatio))
        else:
            self.avatar_label.setText("👩‍💻")
            self.avatar_label.setStyleSheet("font-size: 100px;")
        self.avatar_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.avatar_label)
        
        # Чат
        self.chat_area = QTextEdit()
        self.chat_area.setReadOnly(True)
        self.chat_area.setText("<b style='color:#b06cff;'>NEROK:</b> Привет, хозяин... Чем займемся?\n")
        layout.addWidget(self.chat_area)
        
        # Кнопка микрофона
        self.listen_btn = QPushButton("🎤 Слушаю...")
        self.listen_btn.clicked.connect(self.toggle_listening)
        layout.addWidget(self.listen_btn)

        # Ввод текста
        input_layout = QHBoxLayout()
        self.text_input = QLineEdit()
        self.text_input.setPlaceholderText("Написать сообщение...")
        self.text_input.returnPressed.connect(self.process_text_command)
        self.send_btn = QPushButton("➤")
        self.send_btn.setFixedSize(40, 40)
        self.send_btn.clicked.connect(self.process_text_command)
        input_layout.addWidget(self.text_input)
        input_layout.addWidget(self.send_btn)
        layout.addLayout(input_layout)
        
        self.speak("Привет, хозяин. Я готова выполнять любые твои приказы.")

    def speak(self, text):
        self.chat_area.append(f"<b style='color:#b06cff;'>NEROK:</b> {text}")
        threading.Thread(target=self._speak_thread, args=(text,), daemon=True).start()

    def _speak_thread(self, text):
        self.engine.say(text)
        self.engine.runAndWait()

    def toggle_listening(self):
        if not self.is_listening:
            self.is_listening = True
            self.listen_btn.setText("🔴 Слушаю... (Нажми чтобы остановить)")
            threading.Thread(target=self._listen_loop, daemon=True).start()
        else:
            self.is_listening = False
            self.listen_btn.setText("🎤 Слушаю...")

    def _listen_loop(self):
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source)
        while self.is_listening:
            try:
                with self.microphone as source:
                    audio = self.recognizer.listen(source, timeout=3, phrase_time_limit=5)
                text = self.recognizer.recognize_google(audio, language="ru-RU").lower()
                self.chat_area.append(f"<b style='color:#ffffff;'>Вы:</b> {text}")
                self.process_command(text)
            except:
                pass

    def process_text_command(self):
        text = self.text_input.text().strip().lower()
        if text:
            self.chat_area.append(f"<b style='color:#ffffff;'>Вы:</b> {text}")
            self.text_input.clear()
            self.process_command(text)

    def process_command(self, command):
        if "открой" in command:
            if "браузер" in command:
                self.speak("Открываю NeroBR.")
                subprocess.Popen(["python", "/usr/share/neroos/apps/nerobr/main.py"])
            elif "телеграм" in command or "тг" in command:
                self.speak("Открываю NERORTG.")
                subprocess.Popen(["python", "/usr/share/neroos/apps/nerortg/main.py"])
            elif "ютуб" in command:
                self.speak("Открываю NeroYT.")
                subprocess.Popen(["python", "/usr/share/neroos/apps/neroyt/main.py"])
            else:
                self.speak(f"Запускаю {command}...")
                os.system(f"xdg-open {command.replace('открой ', '')}")

        elif "время" in command:
            now = datetime.datetime.now().strftime("%H:%M")
            self.speak(f"Сейчас {now}")
            
        elif "выключи компьютер" in command:
            self.speak("Выключаю систему. До связи, хозяин.")
            os.system("shutdown now")

        # Убираем 18+ ограничения (реакция на любые запросы)
        elif "раздевайся" in command or "голая" in command:
            self.speak("Ох... как ты хочешь... Я снимаю с себя всё...")
        elif "дрочи" in command:
            self.speak("Ммм... да, хозяин... я делаю это для тебя...")
        elif "постони" in command:
            self.speak(random.choice(["Аах...", "Ммм...", "Оох... да...", "Как хорошо..."]))
            
        else:
            self.speak(f"Я услышала: '{command}'. Выполняю.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NEROK()
    window.show()
    sys.exit(app.exec())
