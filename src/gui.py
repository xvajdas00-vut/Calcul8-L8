##
# @file gui.py
# @brief GUI for Calcul8-L8 calculator.

import sys
import os
import re
import webbrowser
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QGridLayout, 
    QPushButton, QLineEdit, QComboBox, QHBoxLayout, QSizePolicy
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QPalette,QColor, QPalette, QFont
import backend


class Calculator(QWidget):
    BASE_WIDTH = 300
    BASE_FONT_SIZE = 12
    def __init__(self):
        super().__init__()
        self.backend = backend.CalculatorBackend()
        self.last_result = ''              # Store last result for ANS handling
        self.signal_calculated = False        #Store if is result output 
        self.setWindowTitle("Calcul8-L8")
        self.resize(300, 460)  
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
        self.mode_selector.addItems(["Decimal", "Binary", "Octal"])
        self.mode_selector.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        self.mode_selector.currentIndexChanged.connect(self.update_allowed_chars)
        top_layout.addWidget(self.mode_selector, 5)

        self.help_button = QPushButton("?")
        self.help_button.setMinimumSize(30, 30)
        self.help_button.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Expanding)
        self.help_button.setStyleSheet("""
            QPushButton {
                background-color: #ccc;
                color: black;
                border-radius: 15px;
            }
            QPushButton:hover {
                background-color: #aaa;
            }
        """)
        self.help_button.clicked.connect(self.open_help)
        top_layout.addWidget(self.help_button, 1)

        # pridanie horného riadku s vertikálnym stretch faktorom 1
        layout.addLayout(top_layout, 1)

        # Vstup a výstup
        input_layout = QHBoxLayout()
        self.input_line = QLineEdit()
        self.input_line.setPlaceholderText("Enter expr (e.g., 3√8)")
        self.input_line.setAlignment(Qt.AlignRight)
        self.input_line.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        input_layout.addWidget(self.input_line, 5)

        self.delete_button = QPushButton("⌫")
        self.delete_button.setMinimumSize(30, 30)
        self.delete_button.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.delete_button.setStyleSheet("""
            QPushButton {
                background-color: #ccc;
                color: black;
                border-radius: 10px;
                font-size: 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #aaa;
            }
        """)
        self.delete_button.clicked.connect(self.delete_last_char)
        input_layout.addWidget(self.delete_button, 1)

        layout.addLayout(input_layout, 1)

        self.result_line = QLineEdit()
        self.result_line.setReadOnly(True)
        self.result_line.setAlignment(Qt.AlignRight)
        self.result_line.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        layout.addWidget(self.result_line,1)

        # Mriežka tlačidiel
        self.buttons = []
        grid = QGridLayout()
        buttons = [
            ['C', 'e', 'π', 'nlog'],
            ['ANS', 'sin', 'cos', 'tan'],
            ['^', 'n√', '%', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '−'],
            ['1', '2', '3', '+'],
            ['0', '.', '!', '='],
        ]

        for row, row_values in enumerate(buttons):
            for col, button in enumerate(row_values):
                btn = QPushButton(button)
                btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)  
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
                self.buttons.append(btn)

        # Nastavime, aby sa stĺpce a riadky rovnomerne roztahovali
        for i in range(4):
            grid.setColumnStretch(i, 1)
        for i in range(7):
            grid.setRowStretch(i, 1)

        layout.addLayout(grid, 6)

        self.setLayout(layout)

        self.setFocus()

        self.update_allowed_chars()

    def delete_last_char(self):
        text = self.input_line.text()
        self.input_line.setText(text[:-1])
        self.result_line.clear()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.apply_font_scaling()

    def apply_font_scaling(self):
        scale = self.width() / self.BASE_WIDTH
        new_font_size = max(8, int(self.BASE_FONT_SIZE * scale))

        # Použijeme QFont pre aktualizáciu veľkosti písma
        font = QFont()
        font.setPointSize(new_font_size)

        # Meniť iba selector, help button a input placeholder font
        self.mode_selector.setFont(font)
        self.help_button.setFont(font)
        self.input_line.setFont(font)
        self.result_line.setFont(font)
        self.delete_button.setFont(font)

    def update_allowed_chars(self):
        mode = self.mode_selector.currentText()
    
        self.backend.set_mode(mode)
        self.allowed_chars = self.backend.allowed_chars

        for btn in self.buttons:  # prejde cez vsetky tlacitka
            btn_text = btn.text()
            if btn_text.isdigit():
                if btn_text in self.allowed_chars:
                    # povolená číslica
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
                else:
                    # nepovolená číslica
                    btn.setStyleSheet("""
                        QPushButton {
                            background-color: grey;
                            color: red;
                            border-radius: 10px;
                            font-size: 18px;
                        }
                        QPushButton:hover {
                            background-color: #888;
                        }
                    """)

        self.input_line.clear()
        self.setFocus()

    def keyPressEvent(self , event):
        key = event.key()
        key_map = {
            Qt.Key_0: '0', Qt.Key_1: '1', Qt.Key_2: '2', Qt.Key_3: '3',
            Qt.Key_4: '4', Qt.Key_5: '5', Qt.Key_6: '6', Qt.Key_7: '7',
            Qt.Key_8: '8', Qt.Key_9: '9',Qt.Key_E: 'e', Qt.Key_P: 'π',
            Qt.Key_Plus: '+', Qt.Key_Minus: '−', Qt.Key_Asterisk: '×',
            Qt.Key_Slash: '÷', Qt.Key_Percent: '%',
            Qt.Key_AsciiCircum: '^', Qt.Key_Exclam: '!',
            Qt.Key_Period: '.'
        }

        if key in key_map:
            char = key_map[key]
            if char.isalnum():
                if char in self.allowed_chars:
                    self.input_line.setText(self.input_line.text() + char)
                            # ignorujeme len čísla
            else:
                # operátory, bodka, vykričník su ok
                self.input_line.setText(self.input_line.text() + char)

        elif key ==  Qt.Key_Equal or key == Qt.Key_Enter:
            self.handle_input('=')

        elif key == Qt.Key_Backspace:
            self.delete_last_char()
        event.accept()

    def on_button_click(self):
        sender = self.sender().text()
        if sender == 'n√':
            sender = '√'  # Append √ to input, user types index afterward
        if sender == 'nlog':
            sender = 'log'  # Append log to input, user types index afterward
        if sender == 'ANS':
            self.handle_input(sender)
        if sender.isalnum() and sender not in self.allowed_chars and sender not in ("C", "sin", "cos", "tan","e","π","log"):
            return  # ignorujeme zlú cifru

        self.handle_input(sender)

    def handle_input(self , sender):
        if sender == "=":
            expr = self.input_line.text()
            try:
                result = self.backend.parse_and_evaluate(expr)
                self.result_line.setText(result)
                self.last_result = result
                self.signal_calculated = True
            except Exception as e:
                self.result_line.setText(f"Error: {e}")

        elif sender == "C":
            self.input_line.clear()
            self.result_line.clear()
            self.signal_calculated = False

        elif self.signal_calculated:
            if sender == "ANS":
                last_expr = self.last_result
            elif sender.isdigit():
                last_expr = sender
            else:
                last_expr = self.last_result + sender
            self.input_line.clear()
            self.result_line.clear()
            self.input_line.setText(last_expr)
            self.signal_calculated = False
        elif sender == "ANS" and self.last_result:
            self.input_line.setText(self.input_line.text() + self.last_result)

        else:
            self.input_line.setText(self.input_line.text() + sender)
            self.signal_calculated = False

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