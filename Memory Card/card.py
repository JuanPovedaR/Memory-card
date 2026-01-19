from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QVBoxLayout, QGroupBox, QRadioButton, QPushButton, QLabel

app = QApplication([])
window = QWidget()
window.setWindowTitle("Memo card")

btn_ok = QPushButton("Answer")
lb_question = QLabel("--------------------")

RadioGroupBox = QGroupBox("Answer options")
rbtn_1 = QRadioButton("----------")
rbtn_2 = QRadioButton("----------")
rbtn_3 = QRadioButton("----------")
rbtn_4 = QRadioButton("----------")

layout_ans1 = QHBoxLayout()
layout_ans2 = QHBoxLayout()
layout_ans3 = QHBoxLayout()
layout_ans2.addWidget(rbtn_1)
layout_ans2.addWidget(rbtn_2)
layout_ans3.addWidget(rbtn_3)
layout_ans3.addWidget(rbtn_4)

layout_ans1.addLayout(layout_ans2)

layout_ans1.addLayout(layout_ans3)

RadioGroupBox.setLayout(layout_ans1)
layout_line1 = QHBoxLayout()
layout_line2 = QHBoxLayout()
layout_line3 = QHBoxLayout()

layout_line1.addWidget(lb_question, alignment = ((Qt.AlignHCenter | Qt.AlignVCenter)))
layout_line2.addWidget(RadioGroupBox)
layout_line3.addStretch(1)
layout_line3.addWidget(btn_ok, stretch = 2)

layout_line3.addStretch(1)
layout_card = QVBoxLayout()

layout_card.addLayout(layout_line1, stretch = 2)
layout_card.addLayout(layout_line1, stretch = 8)
layout_card.addStretch(1)
layout_card.addLayout(layout_line1, stretch = 1)
layout_card.addStretch(1)
layout_card.setSpacing(5)

window.setLayout(layout_card)
window.show()
app.exec()









