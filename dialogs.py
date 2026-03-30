from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDialog, QDialogButtonBox, QLineEdit, QLabel, QVBoxLayout


class TextInputDialog(QDialog):
    def __init__(self, title: str, label_text: str, default_value: str = "", parent=None, ok_text: str = "Создать") -> None:
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setModal(True)
        self.resize(380, 140)

        self.label = QLabel(label_text)
        self.input = QLineEdit()
        self.input.setText(default_value)
        self.input.selectAll()
        self.input.returnPressed.connect(self.accept)

        self.buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)

        ok_button = self.buttons.button(QDialogButtonBox.StandardButton.Ok)
        cancel_button = self.buttons.button(QDialogButtonBox.StandardButton.Cancel)

        if ok_button:
            ok_button.setText(ok_text)
            ok_button.clicked.connect(self.accept)
            ok_button.setDefault(True)

        if cancel_button:
            cancel_button.setText("Отмена")
            cancel_button.clicked.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)
        layout.addWidget(self.label)
        layout.addWidget(self.input)
        layout.addWidget(self.buttons)

    def showEvent(self, event) -> None:
        super().showEvent(event)
        self.input.setFocus()
        self.input.selectAll()

    def get_value(self) -> str:
        return self.input.text().strip()
