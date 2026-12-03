# /apps/nerostore/main.py
import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QPushButton, QFrame, QGridLayout, 
                             QScrollArea, QProgressBar, QListWidget, QListWidgetItem)
from PyQt6.QtGui import QIcon, QPixmap, QFont
from PyQt6.QtCore import Qt, QTimer

class StoreCard(QFrame):
    def __init__(self, title, category, icon_text):
        super().__init__()
        self.setFixedSize(200, 260)
        self.setStyleSheet("""
            QFrame {
                background-color: #140a24;
                border: 1px solid #4a1a7a;
                border-radius: 15px;
            }
            QFrame:hover { border: 1px solid #b06cff; }
        """)
        layout = QVBoxLayout(self)
        
        # Иконка-заглушка
        icon = QLabel(icon_text)
        icon.setStyleSheet("font-size: 60px;")
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(icon)
        
        title_lbl = QLabel(title)
        title_lbl.setStyleSheet("font-size: 16px; font-weight: bold; color: #ffffff;")
        title_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title_lbl)
        
        cat_lbl = QLabel(category)
        cat_lbl.setStyleSheet("font-size: 12px; color: #b06cff;")
        cat_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(cat_lbl)
        
        btn = QPushButton("Установить")
        btn.setStyleSheet("background-color: #8a2be2; color: white; border-radius: 10px; padding: 8px; font-weight: bold;")
        layout.addWidget(btn)

class NeroStore(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("NeroStore")
        self.resize(1200, 800)
        
        self.setStyleSheet("""
            QMainWindow { background-color: #0a0514; }
            QListWidget { background-color: #140a24; color: #ffffff; border: none; font-size: 14px; }
            QListWidget::item { padding: 15px; border-radius: 10px; }
            QListWidget::item:selected { background-color: #8a2be2; }
            QLabel { color: #ffffff; }
        """)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        
        # Левая панель (Навигация)
        self.sidebar = QListWidget()
        self.sidebar.addItems(["🏠 Главная", "🎮 Игры", "📱 Приложения", "🪟 Windows", "🤖 Android", "🐧 Linux", "⚙️ Обновления"])
        self.sidebar.setFixedWidth(200)
        main_layout.addWidget(self.sidebar)
        
        # Правая панель (Контент)
        right_panel = QVBoxLayout()
        
        header = QLabel("NeroStore")
        header.setStyleSheet("font-size: 24px; font-weight: bold; color: #b06cff; padding: 10px;")
        right_panel.addWidget(header)
        
        # Сетка карточек
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; background-color: transparent; }")
        
        grid_widget = QWidget()
        grid_layout = QGridLayout(grid_widget)
        
        apps = [
            ("Steam", "Игры", "🎮"),
            ("GTA V", "Игры", "🚗"),
            ("Roblox", "Игры", "🧱"),
            ("Discord", "Общение", "💬"),
            ("Telegram", "Общение", "✈️"),
            ("Firefox", "Браузер", "🦊"),
            ("OBS Studio", "Медиа", "🎥"),
            ("Minecraft", "Игры", "⛏️")
        ]
        
        for i, (title, cat, icon) in enumerate(apps):
            card = StoreCard(title, cat, icon)
            row, col = divmod(i, 4)
            grid_layout.addWidget(card, row, col)
            
        scroll.setWidget(grid_widget)
        right_panel.addWidget(scroll)
        
        main_layout.addLayout(right_panel, 4)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NeroStore()
    window.show()
    sys.exit(app.exec())
