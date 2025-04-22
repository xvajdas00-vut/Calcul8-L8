##
# @file gui.py
# @brief GUI for Calcul8-L8 calculator.
# @author xvajdas00
# @TODO Alot xd
#

import sys
import os
import re
import webbrowser
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QGridLayout,
    QPushButton, QLineEdit, QComboBox, QHBoxLayout
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QPalette, QKeyEvent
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

        # Horný riadok s výberom sústavy a tlačidlom ?
        top_layout = QHBoxLayout()

        self.mode_selector = QComboBox()
        self.mode_selector.addItems(["Decimal", "Binary", "Hexadecimal"])
        self.mode_selector.setFixedWidth(210)
        top_layout.addWidget(self.mode_selector)

        help_button = QPushButton("?")
        help_button.setFixedSize(30, 30)
        help_button.setStyleSheet("""
            QPushButton {
                background-color: #ccc;
                color: black;
                border-radius: 15px;
                font-size: 16px;
            }
            QPushButton:hover {
                background-color: #aaa;
            }
        """)
        help_button.clicked.connect(self.open_help)
        top_layout.addWidget(help_button)

        layout.addLayout(top_layout)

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
        
        self.setFocus()



    def keyPressEvent(self , event):
        key = event.key()
        key_map = {
            Qt.Key_0: '0', Qt.Key_1: '1', Qt.Key_2: '2', Qt.Key_3: '3',
            Qt.Key_4: '4', Qt.Key_5: '5', Qt.Key_6: '6', Qt.Key_7: '7',
            Qt.Key_8: '8', Qt.Key_9: '9',
            Qt.Key_Plus: '+', Qt.Key_Minus: '−', Qt.Key_Asterisk: '×',
            Qt.Key_Slash: '÷', Qt.Key_Percent: '%',
            Qt.Key_AsciiCircum: '^', Qt.Key_Exclam: '!',
            Qt.Key_Period: '.'
        }

        if key in key_map:
            self.input_line.setText(self.input_line.text() + key_map[key])
        elif key ==  Qt.Key_Equal or key == Qt.Key_Enter:
            self.handle_input('=')

        elif key == Qt.Key_Backspace:
            text = self.input_line.text()
            self.input_line.setText(text[:-1])
        
        event.accept()
        
    def on_button_click(self):
        sender = self.sender().text()
        self.handle_input(sender)

    def handle_input(self , sender):
        if sender == "=":
            try:
                expression = self.input_line.text().replace('÷', '/').replace('×', '*').replace('−', '-')
                # Rozdeliť výraz na operandy a operátor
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

    def open_help(self):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        help_file_path = os.path.join(current_dir, "napoveda.pdf")
        if os.path.exists(help_file_path):
            webbrowser.open(f"file://{help_file_path}")
        else:
            self.result_line.setText("Error: Help file not found")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = Calculator()
    win.show()
    sys.exit(app.exec_())