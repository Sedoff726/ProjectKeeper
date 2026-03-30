APP_STYLE = """
/* ==================== GLOBAL ==================== */
QWidget {
    background-color: #0A0C0E;
    color: #E6EDF3;
    font-family: "Segoe UI Variable", "Segoe UI", system-ui;
    font-size: 14px;
}

QMainWindow {
    background-color: #050708;
}

/* ==================== LEFT SIDEBAR (как в Quick Access) ==================== */
QFrame#sidebarPanel {
    background-color: #0F1318;
    border-right: 1px solid #252A32;
    border-top: 1px solid transparent;
    border-bottom: 1px solid transparent;
    border-radius: 0;
    /* лёгкая тень справа */
    box-shadow: 4px 0 8px -2px rgba(0, 0, 0, 0.3);
}

/* ==================== MAIN CONTENT ==================== */
QFrame#contentPanel {
    background-color: #0A0C0E;
    border: none;
}

/* ==================== TYPOGRAPHY ==================== */
QLabel#titleLabel {
    font-size: 32px;
    font-weight: 700;
    color: #FFFFFF;
    letter-spacing: -0.5px;
}

QLabel#mutedLabel {
    color: #9CA9B8;
    font-size: 13px;
}

/* ==================== BUTTONS (минимализм Windows 11) ==================== */
QPushButton {
    background-color: transparent;
    border: 1px solid #2A2F35;
    border-radius: 12px;
    padding: 10px 24px;
    color: #E0EDF5;
    font-weight: 600;
}

QPushButton:hover {
    background-color: #1E2228;
    border-color: #00A8FF;
}

QPushButton:pressed {
    background-color: #00A8FF;
    color: #0A0C0E;
}

QPushButton#accentButton {
    background-color: #00A8FF;
    border: none;
    color: #0A0C0E;
    font-weight: 700;
    padding: 14px 32px;
    font-size: 15px;
}

QPushButton#accentButton:hover {
    background-color: #33C0FF;
}

QPushButton#dangerButton {
    color: #FF8A8A;
}

/* ==================== LISTS (плоские, как в Проводнике) ==================== */
QListWidget {
    background: transparent;
    border: none;
    outline: none;
    padding: 8px 0;
}

QListWidget::item {
    padding: 10px 20px;
    border-radius: 0;
    margin: 2px 8px;
}

QListWidget::item:hover {
    background-color: #1E2228;
}

QListWidget::item:selected {
    background-color: #00A8FF;
    color: #0A0C0E;
}

/* Топ-поиск */
QLineEdit#topSearch {
    background-color: #11151A;
    border: 1px solid #2A2F35;
    border-radius: 8px;
    padding: 12px 20px;
    font-size: 14px;
}

QLineEdit#topSearch:focus {
    border-color: #00A8FF;
}

/* Splitter */
QSplitter::handle {
    background-color: #252A32;
    width: 1px;
    margin: 0 4px;
}
"""