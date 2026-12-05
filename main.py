from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QTableWidgetItem
)
from PyQt6 import uic
import sys
import sqlite3


class Coffee(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        uic.loadUi('main.ui', self)
        self.showinfo()

    def showinfo(self):
        with sqlite3.connect("coffee.sqlite") as con:
            cur = con.cursor()
            coffees = cur.execute(
                """
                SELECT *
                FROM coffee
                """
            ).fetchall()
        cur.close()
        self.tableWidget.setRowCount(len(coffees))
        self.tableWidget.setColumnCount(7)
        self.tableWidget.setHorizontalHeaderLabels(["ID", "Название сорта", "Степень обжарки", "Молотый/В зернах", "Описание вкуса", "Цена", "Объем упаковки"])

        for i, elem in enumerate(coffees):
            for j, val in enumerate(elem):
                self.tableWidget.setItem(i, j, QTableWidgetItem(str(val)))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    res = Coffee()
    res.show()
    sys.exit(app.exec())