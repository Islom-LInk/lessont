import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLabel, QLineEdit, QComboBox, QCheckBox,
    QPushButton, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QHBoxLayout, QGridLayout, QMessageBox
)
from PyQt6.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Моя библиотека")
        self.setMinimumSize(800, 500)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout()
        central_widget.setLayout(main_layout)


        form_layout = QVBoxLayout()

        self.input_title = QLineEdit()
        form_layout.addWidget(QLabel("Название:"))
        form_layout.addWidget(self.input_title)


        self.input_author = QLineEdit()
        form_layout.addWidget(QLabel("Автор:"))
        form_layout.addWidget(self.input_author)


        self.input_year = QLineEdit()
        form_layout.addWidget(QLabel("Год:"))
        form_layout.addWidget(self.input_year)


        self.combo_genre = QComboBox()
        self.combo_genre.addItems(["Роман", "Детектив", "Фантастика"])
        form_layout.addWidget(QLabel("Жанр:"))
        form_layout.addWidget(self.combo_genre)


        self.check_read = QCheckBox("Прочитано")
        form_layout.addWidget(self.check_read)

        self.btn_add = QPushButton("Добавить")
        self.btn_clear = QPushButton("Очистить")
        self.btn_exit = QPushButton("Выход")

        form_layout.addWidget(self.btn_add)
        form_layout.addWidget(self.btn_clear)
        form_layout.addWidget(self.btn_exit)
        form_layout.addStretch()


        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels([
            "Название", "Автор", "Год", "Жанр", "Прочитано"
        ])
        self.table.setSortingEnabled(True)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

        main_layout.addLayout(form_layout, 1)
        main_layout.addWidget(self.table, 2)

        self.statusBar().showMessage("Готово")


        self.btn_add.clicked.connect(self.add_book)
        self.btn_clear.clicked.connect(self.clear_form)
        self.btn_exit.clicked.connect(self.close)

    def add_book(self):
        title = self.input_title.text().strip()
        author = self.input_author.text().strip()
        year = self.input_year.text().strip()
        genre = self.combo_genre.currentText()
        read = "Да" if self.check_read.isChecked() else "Нет"

        if not title or not author:
            QMessageBox.warning(self, "Ошибка", "Название и автор обязательны!")
            return

        row = self.table.rowCount()
        self.table.insertRow(row)

        self.table.setItem(row, 0, QTableWidgetItem(title))
        self.table.setItem(row, 1, QTableWidgetItem(author))
        self.table.setItem(row, 2, QTableWidgetItem(year))
        self.table.setItem(row, 3, QTableWidgetItem(genre))
        self.table.setItem(row, 4, QTableWidgetItem(read))

        self.statusBar().showMessage("Книга добавлена!", 3000)

    def clear_form(self):
        self.input_title.clear()
        self.input_author.clear()
        self.input_year.clear()
        self.combo_genre.setCurrentIndex(0)
        self.check_read.setChecked(False)
        self.statusBar().showMessage("Форма очищена", 3000)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
