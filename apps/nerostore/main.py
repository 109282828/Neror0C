# /apps/nerostore/main.py
import sys
import subprocess
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QPushButton, QFrame, QGridLayout, 
                             QScrollArea, QProgressBar, QListWidget, QTextEdit)
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import Qt, QThread, pyqtSignal

# Класс для установки в фоне (чтобы не зависал интерфейс)
class InstallWorker(QThread):
    progress_update = pyqtSignal(str)
    finished = pyqtSignal(str, bool)

    def __init__(self, app_name, install_cmd):
        super().__init__()
        self.app_name = app_name
        self.install_cmd = install_cmd

    def run(self):
        self.progress_update.emit(f"Начинаю установку {self.app_name}...")
        try:
            # Запуск реальной команды установки
            process = subprocess.Popen(self.install_cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            
            for line in process.stdout:
                self.progress_update.emit(line.strip())
            
            process.wait()
            if process.returncode == 0:
                self.finished.emit(self.app_name, True)
            else:
                self.finished.emit(self.app_name, False)
        except Exception as e:
            self.progress_update.emit(f"Ошибка: {e}")
            self.finished.emit(self.app_name, False)

class StoreCard(QFrame):
    def __init__(self, title, category, icon_text, install_cmd, parent_store):
        super().__init__()
        self.title = title
        self.install_cmd = install_cmd
        self.parent_store = parent_store
        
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
        
        self.btn = QPushButton("Установить")
        self.btn.setStyleSheet("background-color: #8a2be2; color: white; border-radius: 10px; padding: 8px; font-weight: bold;")
        self.btn.clicked.connect(self.start_install)
        layout.addWidget(self.btn)

    def start_install(self):
        self.btn.setText("Установка...")
        self.btn.setEnabled(False)
        self.parent_store.show_console()
        self.parent_store.worker = InstallWorker(self.title, self.install_cmd)
        self.parent_store.worker.progress_update.connect(self.parent_store.log_to_console)
        self.parent_store.worker.finished.connect(self.install_finished)
        self.parent_store.worker.start()

    def install_finished(self, app_name, success):
        if success:
            self.btn.setText("Установлено")
            self.btn.setStyleSheet("background-color: #2a1545; color: #b06cff; border-radius: 10px; padding: 8px;")
            self.parent_store.log_to_console(f"[УСПЕХ] {app_name} успешно установлен.")
        else:
            self.btn.setText("Ошибка")
            self.btn.setEnabled(True)
            self.parent_store.log_to_console(f"[ОШИБКА] Не удалось установить {app_name}.")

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
            QTextEdit { background-color: #000000; color: #00ff00; font-family: monospace; border: 1px solid #4a1a7a; }
        """)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        
        # Левая панель
        self.sidebar = QListWidget()
        self.sidebar.addItems(["🏠 Главная", "🎮 Игры", "📱 Приложения", "🪟 Windows", "🤖 Android", "🐧 Linux", "⚙️ Обновления"])
        self.sidebar.setFixedWidth(200)
        main_layout.addWidget(self.sidebar)
        
        # Правая панель
        right_panel = QVBoxLayout()
        header = QLabel("NeroStore")
        header.setStyleSheet("font-size: 24px; font-weight: bold; color: #b06cff; padding: 10px;")
        right_panel.addWidget(header)
        
        # Сетка приложений
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; background-color: transparent; }")
        
        grid_widget = QWidget()
        grid_layout = QGridLayout(grid_widget)
        
        # СПИСОК ПРИЛОЖЕНИЙ (Название, Категория, Иконка, Команда установки)
        # Для Arch Linux используется pacman и flatpak
        apps = [
            ("Steam", "Игры", "🎮", "sudo pacman -S --noconfirm steam"),
            ("Firefox", "Браузер", "🦊", "sudo pacman -S --noconfirm firefox"),
            ("Discord", "Общение", "💬", "sudo pacman -S --noconfirm discord"),
            ("OBS Studio", "Медиа", "🎥", "sudo pacman -S --noconfirm obs-studio"),
            ("GTA V (Proton)", "Игры", "🚗", "sudo pacman -S --noconfirm wine-staging winetricks"),
            ("Roblox (Wine)", "Игры", "🧱", "sudo pacman -S --noconfirm wine-staging"),
            ("Telegram", "Общение", "✈️", "sudo pacman -S --noconfirm telegram-desktop"),
            ("VS Code", "Разработка", "📝", "sudo pacman -S --noconfirm code"),
        ]
        
        for i, (title, cat, icon, cmd) in enumerate(apps):
            card = StoreCard(title, cat, icon, cmd, self)
            row, col = divmod(i, 4)
            grid_layout.addWidget(card, row, col)
            
        scroll.setWidget(grid_widget)
        right_panel.addWidget(scroll)
        
        # Консоль для логов (скрыта по умолчанию)
        self.console = QTextEdit()
        self.console.setReadOnly(True)
        self.console.setFixedHeight(150)
        self.console.hide()
        right_panel.addWidget(self.console)
        
        main_layout.addLayout(right_panel, 4)

    def show_console(self):
        self.console.show()

    def log_to_console(self, text):
        self.console.append(text)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NeroStore()
    window.show()
    sys.exit(app.exec())
