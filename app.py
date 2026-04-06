import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QGridLayout, QPushButton, QLabel)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPalette, QColor

class WatchCalculator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Watch Calculator")
        self.setFixedSize(400, 550)
        
        # Initialize calculator state
        self.current_value = "0"
        self.previous_value = ""
        self.operation = ""
        self.new_number = True
        
        self.init_ui()
        
    def init_ui(self):
        # Main widget and layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout()
        main_widget.setLayout(main_layout)
        
        # Set watch-like background
        palette = QPalette()
        palette.setColor(QPalette.Window, QColor(40, 40, 45))
        self.setPalette(palette)
        self.setAutoFillBackground(True)
        
        # Display
        self.display = QLabel("0")
        self.display.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.display.setStyleSheet("""
            QLabel {
                background-color: #1a1a1a;
                color: #00ff88;
                border: 3px solid #666;
                border-radius: 10px;
                padding: 20px;
                font-family: 'Courier New', monospace;
                font-size: 32px;
                font-weight: bold;
            }
        """)
        main_layout.addWidget(self.display)
        
        # Button grid
        button_layout = QGridLayout()
        button_layout.setSpacing(8)
        main_layout.addLayout(button_layout)
        
        # Button definitions (text, row, col, rowspan, colspan)
        buttons = [
            ('C', 0, 0, 1, 2), ('⌫', 0, 2, 1, 1), ('÷', 0, 3, 1, 1),
            ('7', 1, 0, 1, 1), ('8', 1, 1, 1, 1), ('9', 1, 2, 1, 1), ('×', 1, 3, 1, 1),
            ('4', 2, 0, 1, 1), ('5', 2, 1, 1, 1), ('6', 2, 2, 1, 1), ('-', 2, 3, 1, 1),
            ('1', 3, 0, 1, 1), ('2', 3, 1, 1, 1), ('3', 3, 2, 1, 1), ('+', 3, 3, 1, 1),
            ('0', 4, 0, 1, 2), ('.', 4, 2, 1, 1), ('=', 4, 3, 1, 1),
        ]
        
        for btn_text, row, col, rowspan, colspan in buttons:
            button = QPushButton(btn_text)
            button.setMinimumSize(70, 70)
            button.setFont(QFont('Arial', 18, QFont.Bold))
            
            # Style based on button type
            if btn_text in ['÷', '×', '-', '+', '=']:
                # Operator buttons - gold/brass watch accents
                button.setStyleSheet("""
                    QPushButton {
                        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                          stop:0 #d4af37, stop:1 #b8960c);
                        color: #1a1a1a;
                        border: 2px solid #8b7500;
                        border-radius: 35px;
                        font-weight: bold;
                    }
                    QPushButton:pressed {
                        background-color: #8b7500;
                    }
                """)
            elif btn_text in ['C', '⌫']:
                # Clear buttons - watch bezel style
                button.setStyleSheet("""
                    QPushButton {
                        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                          stop:0 #666, stop:1 #444);
                        color: white;
                        border: 2px solid #888;
                        border-radius: 35px;
                        font-weight: bold;
                    }
                    QPushButton:pressed {
                        background-color: #333;
                    }
                """)
            else:
                # Number buttons - watch dial style
                button.setStyleSheet("""
                    QPushButton {
                        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                          stop:0 #e8e8e8, stop:1 #c0c0c0);
                        color: #1a1a1a;
                        border: 2px solid #999;
                        border-radius: 35px;
                        font-weight: bold;
                    }
                    QPushButton:pressed {
                        background-color: #a0a0a0;
                    }
                """)
            
            button.clicked.connect(lambda checked, text=btn_text: self.button_clicked(text))
            button_layout.addWidget(button, row, col, rowspan, colspan)
    
    def button_clicked(self, text):
        if text.isdigit():
            self.handle_number(text)
        elif text == '.':
            self.handle_decimal()
        elif text in ['÷', '×', '-', '+']:
            self.handle_operator(text)
        elif text == '=':
            self.handle_equals()
        elif text == 'C':
            self.handle_clear()
        elif text == '⌫':
            self.handle_backspace()
    
    def handle_number(self, num):
        if self.new_number:
            self.current_value = num
            self.new_number = False
        else:
            if self.current_value == "0":
                self.current_value = num
            else:
                self.current_value += num
        self.update_display()
    
    def handle_decimal(self):
        if self.new_number:
            self.current_value = "0."
            self.new_number = False
        elif '.' not in self.current_value:
            self.current_value += '.'
        self.update_display()
    
    def handle_operator(self, op):
        if self.operation and not self.new_number:
            self.handle_equals()
        
        self.previous_value = self.current_value
        self.operation = op
        self.new_number = True
    
    def handle_equals(self):
        if not self.operation or not self.previous_value:
            return
        
        try:
            prev = float(self.previous_value)
            curr = float(self.current_value)
            
            if self.operation == '+':
                result = prev + curr
            elif self.operation == '-':
                result = prev - curr
            elif self.operation == '×':
                result = prev * curr
            elif self.operation == '÷':
                if curr == 0:
                    self.current_value = "Error"
                    self.update_display()
                    self.new_number = True
                    return
                result = prev / curr
            
            # Format result
            if result == int(result):
                self.current_value = str(int(result))
            else:
                self.current_value = str(round(result, 8))
            
            self.operation = ""
            self.previous_value = ""
            self.new_number = True
            self.update_display()
        except:
            self.current_value = "Error"
            self.update_display()
            self.new_number = True
    
    def handle_clear(self):
        self.current_value = "0"
        self.previous_value = ""
        self.operation = ""
        self.new_number = True
        self.update_display()
    
    def handle_backspace(self):
        if not self.new_number and len(self.current_value) > 1:
            self.current_value = self.current_value[:-1]
        else:
            self.current_value = "0"
            self.new_number = True
        self.update_display()
    
    def update_display(self):
        display_text = self.current_value
        if len(display_text) > 12:
            display_text = display_text[:12]
        self.display.setText(display_text)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    calculator = WatchCalculator()
    calculator.show()
    sys.exit(app.exec_())
