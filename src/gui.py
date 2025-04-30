##
# @file gui.py
# @brief Graphical user interface for the Calcul8-L8 calculator.
#

import sys
import os
import re
import webbrowser
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QGridLayout, QDialog,QTextEdit,
    QPushButton, QLineEdit, QComboBox, QHBoxLayout, QSizePolicy
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QPalette, QFont,QFontMetrics,  QIcon
import backend

##
# @brief GUI class for the Calcul8-L8 calculator.
#
# This class implements the graphical interface using PyQt5, including input/output
# fields, buttons for operations, and a mode selector for different number systems.
#
class Calculator(QWidget):
    BASE_WIDTH = 300
    BASE_FONT_SIZE = 12
    MIN_FONT = 6
    # @brief Initializes the calculator GUI.
    #
    # Sets up the window, backend, and UI components.
    def __init__(self):
        super().__init__()

        self.backend = backend.CalculatorBackend()
        self.last_result = ''  # Store last result for ANS handling
        self.signal_calculated = False  # Store if result is output
        self.setWindowTitle("Calcul8-L8")
        self.setWindowIcon(QIcon("Calcul8.png"))
        self.resize(300, 460)
        self.init_ui()

    # @brief Sets up the user interface components.
    #
    # Configures the layout, widgets, and styles for the calculator.
    def init_ui(self):
        # Set light gray background for the calculator
        palette = QPalette()
        palette.setColor(QPalette.Background, QColor(240, 240, 240))
        self.setPalette(palette)

        layout = QVBoxLayout()

        # Top row with mode selector and help button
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

        # Add top row with vertical stretch factor 1
        layout.addLayout(top_layout, 1)

        # Input and output fields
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
                background-color: black;
                color: white;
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
        layout.addWidget(self.result_line, 1)

        # Button grid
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

        # Ensure columns and rows stretch evenly
        for i in range(4):
            grid.setColumnStretch(i, 1)
        for i in range(7):
            grid.setRowStretch(i, 1)

        layout.addLayout(grid, 6)

        self.setLayout(layout)

        self.setFocus()

        self.update_allowed_chars()

    # @brief Deletes the last character from the input field.
    #
    # Clears the result field if the input changes.
    def delete_last_char(self):
        text = self.input_line.text()
        self.input_line.setText(text[:-1])
        self.result_line.clear()
        self.adjust_font(self.input_line)
    
    def adjust_font(self, widget):
        # Determine which minimum font to use
        min_font = self.MIN_FONT 
        text = widget.text()
        if not text:
            return
        # Reset to max size based on window scale
        max_size = max(min_font, int(self.BASE_FONT_SIZE * (self.width() / self.BASE_WIDTH)))
        font = widget.font()
        font.setPointSize(max_size)
        fm = QFontMetrics(font)
        too_much = widget.width() - 10
        sz = max_size
        while fm.horizontalAdvance(text) > too_much and sz > min_font:
            sz -= 1
            font.setPointSize(sz)
            fm = QFontMetrics(font)
        widget.setFont(font)

    # @brief Handles window resize events.
    #
    # Applies font scaling based on window size.
    # @param event The resize event.
    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.apply_font_scaling()
        self.adjust_font(self.result_line)
        self.adjust_font(self.input_line)

    # @brief Scales font size based on window width.
    #
    # Adjusts font size for selected widgets to ensure readability.
    def apply_font_scaling(self):
        scale = self.width() / self.BASE_WIDTH
        new_font_size = max(8, int(self.BASE_FONT_SIZE * scale))

        # Use QFont to update font size
        font = QFont()
        font.setPointSize(new_font_size)

        # Update font for selector, help button, and input fields
        self.mode_selector.setFont(font)
        self.help_button.setFont(font)
        self.input_line.setFont(font)
        self.result_line.setFont(font)
        self.delete_button.setFont(font)

    # @brief Updates allowed characters based on the selected mode.
    #
    # Updates button styles and clears input field when mode changes.
    def update_allowed_chars(self):
        mode = self.mode_selector.currentText()
        self.backend.set_mode(mode)
        self.allowed_chars = self.backend.allowed_chars

        for btn in self.buttons:  # prejde cez vsetky tlacitka
            btn_text = btn.text()
            if self.backend.base == 10:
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
            elif btn_text in self.allowed_chars:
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
        self.result_line.clear()
        self.last_result = ''
        self.setFocus()


    # @brief Handles keyboard input events.
    #
    # Maps keys to calculator inputs and processes them.
    # @param event The key press event.
    def keyPressEvent(self, event):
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
            char = key_map[key]
            if char.isalnum():
                if char in self.allowed_chars:
                    self.input_line.setText(self.input_line.text() + char)
                    # Ignore only digits
            else:
                # Operators, period, and exclamation are allowed
                self.input_line.setText(self.input_line.text() + char)

        elif key == Qt.Key_Equal or key == Qt.Key_Enter:
            self.handle_input('=')

        elif key == Qt.Key_Backspace:
            self.delete_last_char()
        self.adjust_font(self.input_line)
        event.accept()

    # @brief Handles button click events.
    #
    # Processes button inputs and updates the input field.
    def on_button_click(self):
        sender = self.sender().text()
        if sender == 'n√':
            sender = '√'  # Append √ to input, user types index afterward
        if sender == 'nlog':
            sender = 'log'  # Append log to input, user types index afterward
        if sender == 'ANS':
            self.handle_input('ANS')
            return
        if self.backend.base != 10 and sender not in self.allowed_chars:
            return
        if sender.isalnum() and sender not in self.allowed_chars and sender not in ("C", "sin", "cos", "tan", "e", "π", "log"):
            return  # Ignore invalid digit

        self.handle_input(sender)

    # @brief Processes user input from buttons or keyboard.
    #
    # Evaluates expressions, handles special inputs, and updates the UI.
    # @param sender The input character or command (e.g., "=", "C", "ANS").
    def handle_input(self , sender):
        if sender == "=":
            expr = self.input_line.text()
            try:
                result = self.backend.parse_and_evaluate(expr)
                self.result_line.setText(result)
                self.adjust_font(self.result_line)
                self.last_result = result
                self.signal_calculated = True
            except Exception as e:
                self.result_line.setText(f"Error: {e}")

        elif sender == "C":
            self.input_line.clear()
            self.result_line.clear()
            self.apply_font_scaling()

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
            self.signal_calculated = False
            if self.last_result == '':
                return
            self.input_line.setText(last_expr)
        elif sender == "ANS" and self.last_result:
            self.input_line.setText(self.input_line.text() + self.last_result)
        elif sender == "ANS" and not self.last_result:
            return
        else:
            self.input_line.setText(self.input_line.text() + sender)
            self.signal_calculated = False
        self.adjust_font(self.input_line)

##
# @brief Show a modal help dialog.
# @details Presents supported operations and controls in a read-only window.
    def open_help(self):
        instructions = (
            "<span style='font-size: 30px; color: red;'>Calcul8-L8 Quick Guide:</span><br><br>"
            "- You can punch in stuff with buttons or just type on your keyboard.<br>"
            "- In decimal mode, it handles +, -, ×, ÷, %, ^, √, sin, cos, tan, log, and ! (factorial).<br>"
            "- Binary and octal modes are just for whole numbers – they only support +, -, ×, %, ^.<br>"
            "- No brackets ( ) yet – it just calculates stuff in the order you type it.<br>"
            "- Hit <b>ANS</b> to bring back your last answer.<br>"
            "- <b>C</b> clears everything, and <b>⌫</b> deletes one character at a time.<br><br>"
            "<i>Tip:</i> Trig stuff like sin/cos/tan uses degrees, not radians.<br>"
            "<i>Note:</i> If you're not in decimal mode, division only gives whole numbers – no decimals."
        )
        new_icon = QDialog(self)
        new_icon.setWindowTitle("Help - Calcul8-L8")
        icon_layout = QVBoxLayout(new_icon)
        help_text = QTextEdit()
        help_text.setReadOnly(True)
        help_text.setHtml(instructions)
        help_text.setStyleSheet("""
            QTextEdit {
                background-color: black;
                color: white;
                font-family: Consolas, monospace;
                font-size: 16px;
                padding: 10px;
                border: none;
            }
        """)
        icon_layout.addWidget(help_text)
        new_icon.resize(500, 300)
        new_icon.exec_()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = Calculator()
    
    win.show()
    sys.exit(app.exec_())