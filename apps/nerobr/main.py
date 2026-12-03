# /apps/nerobr/main.py
import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QToolBar, QPushButton, 
                             QLineEdit, QLabel, QWidget, QVBoxLayout)
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEngineProfile, QWebEnginePage
from PyQt6.QtCore import QUrl, Qt
from PyQt6.QtGui import QIcon

class NeroBR(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("NeroBR")
        self.resize(1400, 900)
        
        self.setStyleSheet("""
            QMainWindow { background-color: #0a0514; }
            QToolBar { background-color: #140a24; border-bottom: 2px solid #4a1a7a; padding: 5px; }
            QLineEdit { background-color: #0f081a; color: #ffffff; border: 1px solid #8a2be2; border-radius: 15px; padding: 8px; }
            QPushButton { background-color: transparent; color: #b06cff; border: none; font-size: 16px; padding: 5px 10px; }
        """)

        toolbar = QToolBar()
        self.addToolBar(toolbar)

        back_btn = QPushButton("←")
        back_btn.clicked.connect(lambda: self.browser.back())
        toolbar.addWidget(back_btn)
        
        self.url_bar = QLineEdit()
        self.url_bar.setPlaceholderText("Поиск или адрес...")
        self.url_bar.returnPressed.connect(self.navigate_to_url)
        toolbar.addWidget(self.url_bar)

        self.profile = QWebEngineProfile("NeroProfile", self)
        self.browser = QWebEngineView()
        self.browser.setPage(QWebEnginePage(self.profile, self.browser))
        
        # Стартовая страница (черный фон, неоновый текст)
        html_start = """
        <html>
        <body style="background-color: #0a0514; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0;">
            <h1 style="color: white; text-shadow: 0 0 20px #b06cff, 0 0 40px #8a2be2; font-family: sans-serif; font-size: 60px; letter-spacing: 5px;">ВАС НЕ НАШЛИ</h1>
        </body>
        </html>
        """
        self.browser.setHtml(html_start)
        self.browser.urlChanged.connect(self.update_url_bar)
        self.setCentralWidget(self.browser)

    def navigate_to_url(self):
        url = self.url_bar.text().strip()
        if not url.startswith("http"):
            url = "https://" + url
        self.browser.setUrl(QUrl(url))

    def update_url_bar(self, q):
        self.url_bar.setText(q.toString())

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NeroBR()
    window.show()
    sys.exit(app.exec())
