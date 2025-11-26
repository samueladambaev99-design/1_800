from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
import sys

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("1-800 окно")
        self.resize(600, 400)
        self.label = QLabel("Здесь будет отображён текст")
        self.input = QLineEdit()
        self.input.setPlaceholderText("Введите текст")

        self.btn_display = QPushButton("Показать текст")
        self.btn_exit = QPushButton("Закрыть приложение")
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.input)
        layout.addWidget(self.btn_display)
        layout.addWidget(self.btn_exit)
        self.setLayout(layout)
        self.btn_display.clicked.connect(self.display_text)
        self.btn_exit.clicked.connect(self.close_application)

    def display_text(self):
        text = self.input.text()
        self.label.setText(text)

    def close_application(self):
        self.close()


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
