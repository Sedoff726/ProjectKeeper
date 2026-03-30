APP_STYLE = """
QWidget {
    background-color: #090C12;
    color: #EAF0F7;
    font-family: "Segoe UI Variable", "Segoe UI", system-ui;
    font-size: 14px;
}

QMainWindow {
    background-color: #080B11;
}

QFrame#sidebarPanel {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #121A25, stop:1 #0F1621);
    border: 1px solid #2A3646;
    border-radius: 14px;
}

QFrame#contentPanel {
    background-color: transparent;
    border: none;
}

QLabel#titleLabel {
    font-size: 26px;
    font-weight: 600;
    color: #FFFFFF;
    letter-spacing: 0.2px;
}

QLabel#mutedLabel {
    color: #8E99A8;
    font-size: 12px;
}

QPushButton {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #141D2A, stop:1 #101723);
    border: 1px solid #314055;
    border-radius: 10px;
    padding: 8px 14px;
    color: #E7EEF8;
    font-weight: 500;
}

QPushButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #1A2638, stop:1 #131D2C);
    border-color: #446081;
}

QPushButton:pressed {
    background-color: #162334;
}

QPushButton#accentButton {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #2C7BE8, stop:1 #1E63C4);
    border: 1px solid #4D90EC;
    color: #FFFFFF;
    font-weight: 600;
    padding: 10px 20px;
    font-size: 14px;
}

QPushButton#accentButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #3F8CF4, stop:1 #2A72D7);
    border-color: #77ACF3;
}

QPushButton#dangerButton {
    color: #FF9A9A;
    border-color: #4A2E35;
    background-color: #1A1315;
}

QListWidget {
    background: transparent;
    border: none;
    outline: none;
    padding: 4px 0;
}

QListWidget::item {
    padding: 12px 14px;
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
    background-color: #101722;
    border: 1px solid #2C394B;
    border-radius: 10px;
    padding: 8px;
    selection-background-color: #2A3A4D;
    selection-color: #F1F6FD;
}

QLineEdit:focus,
QTextEdit:focus {
    border: 1px solid #4D77A8;
}

QSplitter::handle {
    background-color: #222A34;
    width: 1px;
    margin: 0 2px;
}

QFrame#glassPanel {
    border: 1px solid #2A3645;
    border-radius: 14px;
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #121A26, stop:1 #0D141E);
}

QLabel#sectionLabel {
    font-size: 12px;
    letter-spacing: 1px;
    text-transform: uppercase;
    color: #8E9AAA;
}
"""
