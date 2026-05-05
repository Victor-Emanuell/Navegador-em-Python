import sys 
from PyQt5.QtCore import *
from PyQt5.QtWidgets import * 
from PyQt5.QtWebEngineWidgets import *

class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl('http://google.com'))
        self.setCentralWidget(self.browser)
        self.showMaximized()

        navbar = QToolBar()
        self.addToolBar(navbar)

        back_btn = QAction('Voltar', self)
        back_btn.triggered.connect(self.browser.back)
        navbar.addAction(back_btn)
        
        self.url_bar = QLineEdit()
        self.url_bar.returnPressed.connect(self.navigate_to_url)
        navbar.addWidget(self.url_bar)

        self.browser.urlChanged.connect(self.update_url)

    def navigate_to_url(self):
            url = self.url_bar.text()
            self.browser.setUrl(QUrl(url))

    def update_url(self, q):
            self.url_bar.setText(q.toString())

app = QApplication(sys.argv)
QApplication.setApplicationName('Navegador SECO')
window = MainWindow()
app.exec_()
