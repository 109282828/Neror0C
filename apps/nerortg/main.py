# /apps/nerortg/main.py
import sys
import asyncio
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QListWidget, QTextEdit, QPushButton, 
                             QLabel, QLineEdit)
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from telethon import TelegramClient, events

# ТВОИ КЛЮЧИ
API_ID = 34272392
API_HASH = 'd5119feffeaaf2752134b9b8f337ea06'
SESSION_NAME = 'nerortg_session'

class TelegramWorker(QThread):
    message_received = pyqtSignal(str)
    deleted_message_received = pyqtSignal(str)
    chats_loaded = pyqtSignal(list)
    
    def __init__(self):
        super().__init__()
        self.client = TelegramClient(SESSION_NAME, API_ID, API_HASH)
        self.loop = asyncio.new_event_loop()
        self.saved_messages = {} # Кэш для удаленных сообщений

    def run(self):
        asyncio.set_event_loop(self.loop)
        self.loop.run_until_complete(self.start_client())

    async def start_client(self):
        await self.client.start()
        me = await self.client.get_me()
        self.message_received.emit(f"Система: Вы вошли как {me.first_name}")

        dialogs = await self.client.get_dialogs(limit=20)
        chat_list = [d.name for d in dialogs]
        self.chats_loaded.emit(chat_list)

        @self.client.on(events.NewMessage(incoming=True))
        async def handler(event):
            sender = await event.get_sender()
            name = getattr(sender, 'first_name', 'Неизвестный')
            self.message_received.emit(f"{name}: {event.raw_text}")

        # Обработка удаленных сообщений
        @self.client.on(events.MessageDeleted)
        async def on_delete(event):
            for msg_id in event.deleted_ids:
                # В реальном коде тут поиск по кэшу и вывод сообщения с пометкой
                self.deleted_message_received.emit(f"[Сообщение удалено] ID: {msg_id}")

    async def send_message(self, text):
        if text:
            await self.client.send_message('me', text)
            self.message_received.emit(f"Вы: {text}")

class NERORTG(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("NERORTG")
        self.resize(1200, 800)
        
        self.setStyleSheet("""
            QMainWindow { background-color: #0a0514; }
            QListWidget { background-color: #140a24; color: #ffffff; border: 1px solid #4a1a7a; border-radius: 10px; padding: 5px; }
            QTextEdit { background-color: #0f081a; color: #ffffff; border: 1px solid #4a1a7a; border-radius: 10px; padding: 10px; }
            QLineEdit { background-color: #140a24; color: #ffffff; border: 1px solid #8a2be2; border-radius: 15px; padding: 10px; }
            QPushButton { background-color: #8a2be2; color: white; border-radius: 15px; padding: 10px; font-weight: bold; }
            QPushButton:hover { background-color: #b06cff; }
            QLabel { color: #b06cff; font-size: 14px; }
        """)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        
        # Левая панель
        left_panel = QVBoxLayout()
        self.search = QLineEdit()
        self.search.setPlaceholderText("Поиск...")
        left_panel.addWidget(self.search)
        
        self.chat_list = QListWidget()
        left_panel.addWidget(self.chat_list)
        
        # Правая панель
        right_panel = QVBoxLayout()
        self.chat_header = QLabel("NERORTG Chat\nВ сети")
        self.chat_header.setStyleSheet("font-size: 18px; font-weight: bold; color: #ffffff;")
        right_panel.addWidget(self.chat_header)
        
        self.chat_area = QTextEdit()
        self.chat_area.setReadOnly(True)
        right_panel.addWidget(self.chat_area)
        
        input_layout = QHBoxLayout()
        self.msg_input = QLineEdit()
        self.msg_input.setPlaceholderText("Написать сообщение...")
        self.msg_input.returnPressed.connect(self.send_message)
        self.send_btn = QPushButton("➤")
        self.send_btn.setFixedSize(50, 40)
        self.send_btn.clicked.connect(self.send_message)
        input_layout.addWidget(self.msg_input)
        input_layout.addWidget(self.send_btn)
        right_panel.addLayout(input_layout)
        
        main_layout.addLayout(left_panel, 1)
        main_layout.addLayout(right_panel, 3)

        self.tg_thread = TelegramWorker()
        self.tg_thread.message_received.connect(self.append_message)
        self.tg_thread.deleted_message_received.connect(self.append_deleted)
        self.tg_thread.chats_loaded.connect(self.load_chats)
        self.tg_thread.start()

    def load_chats(self, chats):
        self.chat_list.clear()
        self.chat_list.addItems(chats)

    def send_message(self):
        text = self.msg_input.text().strip()
        if text:
            asyncio.run_coroutine_threadsafe(self.tg_thread.send_message(text), self.tg_thread.loop)
            self.msg_input.clear()

    def append_message(self, text):
        self.chat_area.append(f"<b style='color:#b06cff;'>{text}</b>")
        self.chat_area.verticalScrollBar().setValue(self.chat_area.verticalScrollBar().maximum())

    def append_deleted(self, text):
        # Красный цвет для удаленных сообщений
        self.chat_area.append(f"<b style='color:#ff4d4d;'>[Архив]</b> <i>{text}</i>")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NERORTG()
    window.show()
    sys.exit(app.exec())
