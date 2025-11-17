from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt


class gui(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # title and fixed sizing behaviour can be controlled
        # here if required by the application shell.
        self.setWindowTitle('Test 10')

        # Use a vertical layout as the main container. The grid layout
        # below holds the labeled input fields; we then stack messages
        # and summary below it.
        layout = QVBoxLayout()

        # Title label at the top of the form. Centered and bold for
        # visual clarity.
        title = QLabel('BILL CALCULATOR')
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet('font-weight: bold; font-size: 14px;')
        layout.addWidget(title)

        # Grid layout for labeled inputs: left column for labels,
        # right column for the corresponding right-aligned QLineEdit.
        grid = QGridLayout()

        
        # Label on the left, numeric input on the right. The input
        # is right-aligned to mimic numeric entry fields you often
        # see on POS or billing screens.
        # Food 
        grid.addWidget(QLabel('Food'), 0, 0, alignment=Qt.AlignmentFlag.AlignLeft)
        self.food_entry = QLineEdit()
        self.food_entry.setAlignment(Qt.AlignmentFlag.AlignRight)
        grid.addWidget(self.food_entry, 0, 1)

        # Drink
        grid.addWidget(QLabel('Drink'), 1, 0, alignment=Qt.AlignmentFlag.AlignLeft)
        self.drink_entry = QLineEdit()
        self.drink_entry.setAlignment(Qt.AlignmentFlag.AlignRight)
        grid.addWidget(self.drink_entry, 1, 1)

        # Dessert
        grid.addWidget(QLabel('Dessert'), 2, 0, alignment=Qt.AlignmentFlag.AlignLeft)
        self.dessert_entry = QLineEdit()
        self.dessert_entry.setAlignment(Qt.AlignmentFlag.AlignRight)
        grid.addWidget(self.dessert_entry, 2, 1)

        
        # A small horizontal group of radio buttons provides common
        # tip percentages. They are added to a QButtonGroup so the
        # controller can easily query the selected id (we use ids 10,
        # 15, 20 to represent percentages directly).
        # Tip radio buttons 
        grid.addWidget(QLabel('Tip'), 3, 0, alignment=Qt.AlignmentFlag.AlignLeft)
        rb_layout = QHBoxLayout()
        self.tip_group = QButtonGroup(self)
        self.rb10 = QRadioButton('10%')
        self.rb15 = QRadioButton('15%')
        self.rb20 = QRadioButton('20%')
        rb_layout.addWidget(self.rb10)
        rb_layout.addWidget(self.rb15)
        rb_layout.addWidget(self.rb20)
        # Use the numeric percentage value as the button id to make
        # it convenient for the controller (checkedId() returns 10/15/20).
        self.tip_group.addButton(self.rb10, 10)
        self.tip_group.addButton(self.rb15, 15)
        self.tip_group.addButton(self.rb20, 20)
        # Default selection is 10% as per project requirement.
        self.rb10.setChecked(True)
        grid.addLayout(rb_layout, 3, 1)

        # Add the grid to the main vertical layout.
        layout.addLayout(grid)

        
        # message_label is used for transient errors or user messages.
        # Shows computed values in a read-only QTextEdit.
        # Message label and summary area 
        self.message_label = QLabel('')
        self.message_label.setStyleSheet('color: red')
        layout.addWidget(self.message_label)

        summary_title = QLabel('SUMMARY')
        summary_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        summary_title.setStyleSheet('font-weight: bold;')
        layout.addWidget(summary_title)

        self.summary_text = QTextEdit()
        self.summary_text.setReadOnly(True)
        layout.addWidget(self.summary_text)

        
        # Submit triggers computation; Clear resets the form. The
        # controller attaches to these signals to implement behavior.
        # Buttons 
        btn_layout = QHBoxLayout()
        self.submit_button = QPushButton('SUBMIT')
        self.clear_button = QPushButton('CLEAR')
        btn_layout.addWidget(self.submit_button)
        btn_layout.addWidget(self.clear_button)
        layout.addLayout(btn_layout)

        # Apply the composed layout to the widget.
        self.setLayout(layout)

    # Convenience accessors used by the logic/controller
    def get_inputs(self):
        # Return raw text from the three entry fields plus the selected
        # tip percentage. If no radio button is selected (unlikely due to
        # default), fall back to 10%.
        tip_id = self.tip_group.checkedId()
        tip = tip_id if tip_id != -1 else 10
        return self.food_entry.text(), self.drink_entry.text(), self.dessert_entry.text(), tip

    def set_summary(self, text: str):
        # Put the formatted summary into the read-only text area and
        # clear any existing error message so the UI stays consistent.
        self.summary_text.setPlainText(text)
        self.message_label.setText('')

    def set_error(self, text: str):
        # Show a single-line error message in the designated label.
        # The controller uses this to surface input parsing or compute
        # errors back to the user.
        self.message_label.setText(text)

    def clear_form(self):
        # Reset all input widgets to their initial state. Note that the
        # radio button for 10% is explicitly re-checked to restore the
        # default tip selection.
        self.food_entry.clear()
        self.drink_entry.clear()
        self.dessert_entry.clear()
        self.rb10.setChecked(True)
        self.summary_text.clear()
        self.message_label.clear()


        