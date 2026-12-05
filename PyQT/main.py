import sys
from PyQt6.QtWidgets import QApplication, QGridLayout, QWidget, QPushButton
import datetime
import to_do_list

class Callendar(QWidget):
    def __init__(self):
        super().__init__()
        self.callendar_date = []
        self.today = datetime.date.today().replace(day=1).weekday()
        self.today_month = datetime.date.today().month
        self.today_year = datetime.date.today().year
        self.first_day_in_month()
        self._build()

    def first_day_in_month(self):
        month_dict = {0: 31, 1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}

        beffor_month = [month_dict.get(self.today_month - 1) - (self.today - i - 1) for i in range(0, self.today)]
        month = [i for i in range (1, month_dict.get(self.today_month))]
        after_month = [i for i in range(1, 43 - len(month) - len(beffor_month))]

        self.callendar_date = beffor_month + month + after_month

    def _build(self):
        self.setWindowTitle("Календарь")
        self.resize(500, 500)
        layout = QGridLayout()
        for i in range(0, len(self.callendar_date)):
            dateButton = QPushButton(str(self.callendar_date[i]))
            layout.addWidget(dateButton, i // 7, i % 7)
            dateButton.clicked.connect()
        self.setLayout(layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Callendar()
    w.show()
    sys.exit(app.exec())