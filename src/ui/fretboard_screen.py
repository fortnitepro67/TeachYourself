"""Fretboard notes tab: which note sits at each string/fret."""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QHeaderView
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor

from src.content.chords import STRING_NAMES
from src.content.fretboard import note_at, FRETS_SHOWN

SHARP_COLOR = QColor("#ebf4ff")


class FretboardScreen(QWidget):
    def __init__(self):
        super().__init__()

        intro = QLabel(
            "Tonalphabet: A-B-C-D-E-F-G, dann wieder A. Zwischen den meisten "
            "Nachbarn liegt ein Halbton (Kreuz/#), ausser zwischen E-F und "
            "B-C - da gibt's keinen Zwischenton. Die Tabelle zeigt, welche "
            "Note auf welcher Saite/Bund liegt (0 = leere Saite)."
        )
        intro.setWordWrap(True)

        table = QTableWidget(len(STRING_NAMES), FRETS_SHOWN + 1)
        table.setHorizontalHeaderLabels([str(f) for f in range(FRETS_SHOWN + 1)])
        table.setVerticalHeaderLabels(reversed(STRING_NAMES))  # low E at the bottom, like a real neck held up
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        for row, string in enumerate(reversed(range(len(STRING_NAMES)))):
            for fret in range(FRETS_SHOWN + 1):
                name = note_at(string, fret)
                item = QTableWidgetItem(name)
                item.setTextAlignment(Qt.AlignCenter)
                if "#" in name:
                    item.setBackground(SHARP_COLOR)
                table.setItem(row, fret, item)

        table.setEditTriggers(QTableWidget.NoEditTriggers)

        layout = QVBoxLayout()
        layout.addWidget(intro)
        layout.addWidget(table)
        self.setLayout(layout)
