import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget, QVBoxLayout

class WindowControl(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('FXPlayer')
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout()
        central.setLayout(layout)
        menuBar= 
if __name__ == "__main__":
    app =QApplication(sys.argv)
    janela=WindowControl()
    janela.show()
    sys.exit(app.exec())