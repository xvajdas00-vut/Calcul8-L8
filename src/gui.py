##
# @file gui.py
# @brief GUI for Calcul8-L8 calculator.
# @author xvajdas00
# @TODO Alot xd
#

import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QGridLayout,
    QPushButton, QLineEdit, QComboBox, QLabel
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QPalette
import lib  # Import matematickej knižnice

class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculator")
        self.setFixedSize(300, 400)
        self.init_ui()

    def init_ui(self):
        # Nastavenie svetlo sivého pozadia kalkulačky
        palette = QPalette()
        palette.setColor(QPalette.Background, QColor(240, 240, 240))
        self.setPalette(palette)

        layout = QVBoxLayout()

        # Horný výberový box
        self.mode_selector = QComboBox()
        self.mode_selector.addItems(["Decimal", "Binary", "Hexadecimal"])
        layout.addWidget(self.mode_selector)

        # Vstup a výstup
        self.input_line = QLineEdit()
        self.input_line.setPlaceholderText("Enter expression")
        self.input_line.setAlignment(Qt.AlignRight)
        layout.addWidget(self.input_line)

        self.result_line = QLineEdit()
        self.result_line.setReadOnly(True)
        self.result_line.setAlignment(Qt.AlignRight)
        layout.addWidget(self.result_line)

        # Mriežka tlačidiel
        grid = QGridLayout()
        buttons = [
            ['^', '√', '%', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '−'],
            ['1', '2', '3', '+'],
            ['0', '.', '!', '='],
        ]

        for row, row_values in enumerate(buttons):
            for col, button in enumerate(row_values):
                btn = QPushButton(button)
                btn.setFixedSize(60, 40)
                btn.setStyleSheet("""
                    QPushButton {
                        background-color: black;
                        color: white;
                        border-radius: 10px;
                        font-size: 18px;
                    }
                    QPushButton:hover {
                        background-color: #444;
                    }
                """)
                btn.clicked.connect(self.on_button_click)
                grid.addWidget(btn, row, col)

        layout.addLayout(grid)
        self.setLayout(layout)

    def on_button_click(self):
        sender = self.sender().text()
        if sender == "=":
            try:
                expression = self.input_line.text().replace('÷', '/').replace('×', '*').replace('−', '-')
                # Rozdeliť výraz na operandy a operátor
                import re
                parts = re.split(r'(\+|\-|\*|\/|%|\^)', expression)
                parts = [p.strip() for p in parts if p.strip()]
                if len(parts) != 3:
                    raise ValueError("Invalid expression format")
                
                a, op, b = parts
                # Konverzia na čísla
                try:
                    a = float(a) if '.' in a else int(a)
                    b = float(b) if '.' in b else int(b)
                except ValueError:
                    raise ValueError("Invalid number format")

                # Volanie funkcií z lib.py
                if op == '+':
                    result = lib.add(a, b)
                elif op == '-':
                    result = lib.subtract(a, b)
                elif op == '*':
                    result = lib.multiply(a, b)
                elif op == '/':
                    result = lib.divide(a, b)
                elif op == '%':
                    if not isinstance(a, int) or not isinstance(b, int):
                        raise ValueError("Modulo requires integers")
                    result = lib.modulo(a, b)
                elif op == '^':
                    if not isinstance(b, int) or b < 0:
                        raise ValueError("Exponent must be a non-negative integer")
                    result = lib.exponentiation(a, b)
                else:
                    raise ValueError("Unsupported operation")
                
                self.result_line.setText(str(result))
            except Exception as e:
                self.result_line.setText(f"Error: {str(e)}")
        elif sender == "!":
            try:
                value = self.input_line.text().strip()
                value = int(value)
                if value < 0:
                    raise ValueError("Factorial requires non-negative integer")
                result = lib.factorial(value)
                self.result_line.setText(str(result))
            except Exception as e:
                self.result_line.setText(f"Error: {str(e)}")
        elif sender == "√":
            try:
                value = float(self.input_line.text().strip())
                if value < 0:
                    raise ValueError("Square root of negative number")
                result = value ** 0.5  # Odmocnina nie je v lib.py
                self.result_line.setText(str(result))
            except Exception as e:
                self.result_line.setText(f"Error: {str(e)}")
        else:
            self.input_line.setText(self.input_line.text() + sender)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = Calculator()
    win.show()
    sys.exit(app.exec_())