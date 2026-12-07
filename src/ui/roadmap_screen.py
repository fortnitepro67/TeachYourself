"""Roadmap tab: ordered beginner steps with a progress checkbox each."""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QCheckBox, QLabel, QScrollArea, QFrame
from PySide6.QtCore import Qt

from src.content.roadmap import ROADMAP
from src.storage.progress import load_done_ids, save_done_ids


class RoadmapScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.done_ids = load_done_ids()

        intro = QLabel(
            "Ein Vorschlag, in welcher Reihenfolge du vorgehen kannst. Hak ab, "
            "was du schon kannst - muss nicht strikt der Reihe nach sein."
        )
        intro.setWordWrap(True)

        outer_layout = QVBoxLayout()
        outer_layout.addWidget(intro)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        inner = QWidget()
        inner_layout = QVBoxLayout()

        for step in ROADMAP:
            box = QFrame()
            box.setFrameShape(QFrame.StyledPanel)
            box_layout = QVBoxLayout()

            checkbox = QCheckBox(step["title"])
            checkbox.setStyleSheet("font-size: 16px; font-weight: bold;")
            checkbox.setChecked(step["id"] in self.done_ids)
            checkbox.toggled.connect(lambda checked, step_id=step["id"]: self._on_toggled(step_id, checked))

            desc = QLabel(step["description"])
            desc.setWordWrap(True)
            if step["tab"]:
                desc.setText(desc.text() + f"  (Tab: {step['tab']})")

            box_layout.addWidget(checkbox)
            box_layout.addWidget(desc)
            box.setLayout(box_layout)
            inner_layout.addWidget(box)

        inner.setLayout(inner_layout)
        scroll.setWidget(inner)
        outer_layout.addWidget(scroll)
        self.setLayout(outer_layout)

    def _on_toggled(self, step_id, checked):
        if checked:
            self.done_ids.add(step_id)
        else:
            self.done_ids.discard(step_id)
        save_done_ids(self.done_ids)
