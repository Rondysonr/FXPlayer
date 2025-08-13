from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QHBoxLayout,
                               QPushButton, QMenu, QVBoxLayout)
from PySide6.QtGui import QAction
from PySide6.QtCore import Qt
import sys

class CustomTitleBar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(30)
        layout = QHBoxLayout()
        layout.setContentsMargins(0,0,0,0)

        self.menu_btn = QPushButton("☰")  # Ícone tipo "hambúrguer"
        self.menu_btn.setFixedSize(30, 30)
        layout.addWidget(self.menu_btn)

        # Menu de opções
        self.menu = QMenu()
        self.menu.addAction(QAction("Opção 1", self))
        self.menu.addAction(QAction("Opção 2", self))
        self.menu_btn.setMenu(self.menu)

        layout.addStretch()
        self.setLayout(layout)

class WindowControl(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint)  # Remove barra padrão
        self.setWindowTitle("FXPlayer")

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        layout = QVBoxLayout()
        self.central_widget.setLayout(layout)

        # Barra de título customizada
        self.title_bar = CustomTitleBar(self)
        layout.addWidget(self.title_bar)

        # Conteúdo abaixo da barra
        # (adicione seus widgets aqui)
        # Exemplo: um botão qualquer
        btn = QPushButton("Botão qualquer")
        layout.addWidget(btn)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = WindowControl()
    janela.resize(400, 300)
    janela.show()
    sys.exit(app.exec())
