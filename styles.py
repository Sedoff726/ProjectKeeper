APP_STYLE = """
QWidget {
    background-color: #1F232A;
    color: #E6EAF1;
    font-family: "Segoe UI Variable", "Segoe UI", system-ui;
    font-size: 14px;
}

QMainWindow {
    background-color: #1A1F26;
}

QFrame#sidebarPanel {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #232932, stop:1 #1E242C);
    border: 1px solid #323A45;
    border-radius: 12px;
}

QFrame#contentPanel {
    background-color: transparent;
    border: none;
}

QLabel#titleLabel {
    font-size: 34px;
    font-weight: 700;
    color: #FFFFFF;
    letter-spacing: 0.2px;
}

QLabel#mutedLabel {
    color: #8E99A8;
    font-size: 12px;
}

QPushButton {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #2B323D, stop:1 #242B35);
    border: 1px solid #3A4451;
    border-radius: 10px;
    padding: 9px 16px;
    color: #E7EEF8;
    font-weight: 500;
}

QPushButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #333C49, stop:1 #2A3340);
    border-color: #4E5C6E;
}

QPushButton:pressed {
    background-color: #232C38;
}

QPushButton#accentButton {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #3C82E8, stop:1 #2E6FCE);
    border: 1px solid #6EA4F3;
    color: #FFFFFF;
    font-weight: 600;
    padding: 10px 20px;
    font-size: 14px;
}

QPushButton#accentButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #4D92F6, stop:1 #3A7BE0);
    border-color: #93BCF8;
}

QPushButton#dangerButton {
    color: #FF9A9A;
    border-color: #4A2E35;
    background-color: #1A1315;
}

QListWidget {
    background: #242B35;
    border: 1px solid #353F4C;
    border-radius: 10px;
    outline: none;
    padding: 4px 0;
}

QListWidget::item {
    padding: 11px 14px;
    border-radius: 8px;
    margin: 2px 0;
    border: 1px solid transparent;
}

QListWidget::item:hover {
    background-color: #1A2433;
    border: 1px solid #2D3D52;
}

QListWidget::item:selected {
    background-color: #20344C;
    color: #F2F7FF;
    border: 1px solid #3F6290;
}

QLineEdit,
QTextEdit {
    background-color: #252D38;
    border: 1px solid #3A4656;
    border-radius: 10px;
    padding: 8px;
    selection-background-color: #2A3A4D;
    selection-color: #F1F6FD;
}

QLineEdit:focus,
QTextEdit:focus {
    border: 1px solid #76A3DD;
}

QSplitter::handle {
    background-color: #3A4350;
    width: 2px;
    margin: 0 3px;
}

QFrame#glassPanel {
    border: 1px solid #374250;
    border-radius: 12px;
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #262E39, stop:1 #202732);
}

QLabel#sectionLabel {
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 0.5px;
    color: #AAB4C3;
}

QDialog {
    background-color: #222A34;
    border: 1px solid #3A4553;
}

QDialog QLabel {
    color: #E8EDF5;
}
"""
