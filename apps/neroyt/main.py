# /apps/neroyt/main.py
import sys
import subprocess
import json
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QListWidget, QPushButton, QLineEdit, 
                             QLabel, QScrollArea, QGridLayout, QFrame, QTextEdit)
from PyQt6.QtGui import QIcon, QPixmap
from PyQt6.QtCore import Qt, QThread, pyqtSignal

# Класс для поиска видео в фоне
class SearchWorker(QThread):
    results_ready = pyqtSignal(list)
    
    def __init__(self, query):
        super().__init__()
        self.query = query

    def run(self):
        # Используем yt-dlp для поиска (формат JSON)
        cmd = f"yt-dlp 'ytsearch10:{self.query}' --dump-json --flat-playlist"
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            videos = []
            for line in result.stdout.strip().split('\n'):
                if line:
                    data = json.loads(line)
                    videos.append({
                        "title": data.get("title", "Без названия"),
                        "channel": data.get("channel", "Неизвестный"),
                        "url": data.get("url", ""),
                        "thumbnail": data.get("thumbnail", "")
                    })
            self.results_ready.emit(videos)
        except Exception as e:
            print(f"Ошибка поиска: {e}")

class NeroYT(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("NeroYT")
        self.resize(1200, 800)
        
        self.setStyleSheet("""
            QMainWindow { background-color: #0a0514; }
            QListWidget { background-color: #140a24; color: #ffffff; border: none; font-size: 14px; }
            QListWidget::item { padding: 15px; border-radius: 10px; }
            QListWidget::item:selected { background-color: #8a2be2; }
            QLineEdit { background-color: #140a24; color: #ffffff; border: 1px solid #8a2be2; border-radius: 15px; padding: 10px; }
            QPushButton { background-color: #8a2be2; color: white; border-radius: 15px; padding: 10px; font-weight: bold; }
            QLabel { color: #ffffff; }
        """)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        
        # Левая панель (Навигация)
        sidebar = QListWidget()
        sidebar.addItems(["🏠 Главная", "🎬 Shorts", "🔔 Подписки", "📜 История", "📁 Плейлисты", "⏳ Смотреть позже", "⚙️ Настройки"])
        sidebar.setFixedWidth(200)
        main_layout.addWidget(sidebar)
        
        # Правая панель (Контент)
        right_panel = QVBoxLayout()
        
        # Поиск
        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Поиск на YouTube...")
        self.search_input.returnPressed.connect(self.search_videos)
        search_btn = QPushButton("🔍")
        search_btn.setFixedSize(50, 40)
        search_btn.clicked.connect(self.search_videos)
        search_layout.addWidget(self.search_input)
        search_layout.addWidget(search_btn)
        right_panel.addLayout(search_layout)
        
        # Плеер (скрыт по умолчанию)
        self.player = QTextEdit()
        self.player.setReadOnly(True)
        self.player.setStyleSheet("background-color: #000; color: #b06cff; font-family: monospace; padding: 20px;")
        self.player.hide()
        right_panel.addWidget(self.player)
        
        # Результаты поиска
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet("QScrollArea { border: none; background-color: transparent; }")
        right_panel.addWidget(self.scroll)
        
        main_layout.addLayout(right_panel, 4)

    def search_videos(self):
        query = self.search_input.text().strip()
        if query:
            self.search_input.setText("Поиск...")
            self.worker = SearchWorker(query)
            self.worker.results_ready.connect(self.display_results)
            self.worker.start()

    def display_results(self, videos):
        scroll_widget = QWidget()
        layout = QVBoxLayout(scroll_widget)
        
        for video in videos:
            frame = QFrame()
            frame.setStyleSheet("QFrame { background-color: #140a24; border-radius: 10px; margin: 5px; }")
            h_layout = QHBoxLayout(frame)
            
            # Превью (заглушка, если нет картинки)
            thumb = QLabel("🎞️")
            thumb.setStyleSheet("font-size: 40px; padding: 10px;")
            h_layout.addWidget(thumb)
            
            # Информация
            info_layout = QVBoxLayout()
            title = QLabel(video['title'])
            title.setStyleSheet("font-size: 16px; font-weight: bold; color: #ffffff;")
            channel = QLabel(video['channel'])
            channel.setStyleSheet("font-size: 12px; color: #b06cff;")
            info_layout.addWidget(title)
            info_layout.addWidget(channel)
            h_layout.addLayout(info_layout)
            
            # Кнопка воспроизведения
            play_btn = QPushButton("▶")
            play_btn.setFixedSize(40, 40)
            play_btn.clicked.connect(lambda checked, url=video['url']: self.play_video(url))
            h_layout.addWidget(play_btn)
            
            layout.addWidget(frame)
            
        self.scroll.setWidget(scroll_widget)

    def play_video(self, url):
        self.player.show()
        self.player.setText(f"Запуск воспроизведения:\n{url}\n\nВ реальной сборке здесь открывается mpv.")
        # Реальный запуск mpv (если установлен)
        # subprocess.Popen(["mpv", f"https://youtube.com{url}"])

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NeroYT()
    window.show()
    sys.exit(app.exec())
