from __future__ import annotations

import logging
from typing import Optional

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QFrame,
    QGraphicsDropShadowEffect,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSplitter,
    QStackedWidget,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from data_manager import DataManager
from dialogs import TextInputDialog

logger = logging.getLogger(__name__)


class ClickableListWidget(QListWidget):
    itemDoubleActivated = Signal(QListWidgetItem)

    def mouseDoubleClickEvent(self, event) -> None:
        item = self.itemAt(event.pos())
        if item:
            self.itemDoubleActivated.emit(item)
        super().mouseDoubleClickEvent(event)


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("Project Keeper")
        self.resize(1360, 860)
        self.setMinimumSize(1120, 720)

        self.data_manager = DataManager()

        self.current_project_id: Optional[str] = None
        self.current_block_id: Optional[str] = None
        self.current_entry_id: Optional[str] = None
        self._ignore_editor_events = False

        self.central = QWidget()
        self.central.setObjectName("rootWidget")
        self.setCentralWidget(self.central)

        self.root_layout = QVBoxLayout(self.central)
        self.root_layout.setContentsMargins(14, 14, 14, 14)
        self.root_layout.setSpacing(0)

        self.stack = QStackedWidget()
        self.root_layout.addWidget(self.stack, 1)

        self.projects_page = self.build_projects_page()
        self.project_page = self.build_project_page()

        self.stack.addWidget(self.projects_page)
        self.stack.addWidget(self.project_page)

        self.refresh_projects_list()
        self.show_projects_page()

    def show_error(self, title: str, message: str) -> None:
        logger.error("%s: %s", title, message)
        QMessageBox.critical(self, title, message)

    def current_search(self) -> str:
        return ""

    # ====================== ГЛАВНЫЙ ЭКРАН (минимализм) ======================
    def build_projects_page(self) -> QWidget:
        page = QWidget()
        outer = QHBoxLayout(page)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        # Левое меню
        sidebar = QFrame()
        sidebar.setObjectName("sidebarPanel")
        sidebar.setFixedWidth(300)
        sidebar_shadow = QGraphicsDropShadowEffect(self)
        sidebar_shadow.setBlurRadius(26)
        sidebar_shadow.setOffset(6, 0)
        sidebar_shadow.setColor(Qt.black)
        sidebar.setGraphicsEffect(sidebar_shadow)
        side = QVBoxLayout(sidebar)
        side.setContentsMargins(8, 16, 8, 16)
        side.setSpacing(6)

        self.projects_list = ClickableListWidget()
        self.projects_list.setObjectName("projectList")
        self.projects_list.itemClicked.connect(self.select_project_from_item)
        self.projects_list.itemDoubleActivated.connect(self.open_project_from_item)
        side.addWidget(self.projects_list, 1)

        # Правая часть — только большая кнопка
        content = QFrame()
        content.setObjectName("contentPanel")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)

        create_container = QVBoxLayout()
        create_container.setAlignment(Qt.AlignCenter)
        create_container.setSpacing(24)

        self.create_project_btn = QPushButton("Создать проект")
        self.create_project_btn.setObjectName("accentButton")
        self.create_project_btn.setMinimumHeight(60)
        self.create_project_btn.setMinimumWidth(280)
        self.create_project_btn.clicked.connect(self.create_project)

        create_container.addStretch()
        create_container.addWidget(self.create_project_btn)
        create_container.addStretch()

        content_layout.addLayout(create_container)

        outer.addWidget(sidebar)
        outer.addWidget(content, 1)
        return page

    # ====================== СТРАНИЦА ПРОЕКТА ======================
    def build_project_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Header
        header = QHBoxLayout()
        header.setContentsMargins(14, 8, 14, 10)

        self.back_btn = QPushButton("← Проекты")
        self.back_btn.clicked.connect(self.go_back_to_projects)

        self.project_title = QLabel("Проект")
        self.project_title.setObjectName("titleLabel")

        header.addWidget(self.back_btn)
        header.addWidget(self.project_title)
        header.addStretch()

        self.rename_project_btn = QPushButton("Переименовать")
        self.delete_project_btn = QPushButton("Удалить")
        self.delete_project_btn.setObjectName("dangerButton")

        self.rename_project_btn.clicked.connect(self.rename_project)
        self.delete_project_btn.clicked.connect(self.delete_project)

        header.addWidget(self.rename_project_btn)
        header.addWidget(self.delete_project_btn)

        layout.addLayout(header)

        toolbar = QHBoxLayout()
        toolbar.setContentsMargins(14, 0, 14, 10)
        toolbar.setSpacing(8)

        self.add_block_btn = QPushButton("+ Блок")
        self.add_block_btn.setObjectName("accentButton")
        self.add_block_btn.clicked.connect(self.create_block)

        self.add_entry_btn = QPushButton("+ Запись")
        self.add_entry_btn.setObjectName("accentButton")
        self.add_entry_btn.clicked.connect(self.create_entry)

        self.delete_entry_btn = QPushButton("Удалить запись")
        self.delete_entry_btn.setObjectName("dangerButton")
        self.delete_entry_btn.clicked.connect(self.delete_entry)

        toolbar.addWidget(self.add_block_btn)
        toolbar.addWidget(self.add_entry_btn)
        toolbar.addWidget(self.delete_entry_btn)
        toolbar.addStretch()
        layout.addLayout(toolbar)

        splitter = QSplitter(Qt.Horizontal)

        # Левый панель (блоки)
        left_panel = QFrame()
        left_panel.setObjectName("glassPanel")
        left_shadow = QGraphicsDropShadowEffect(self)
        left_shadow.setBlurRadius(22)
        left_shadow.setOffset(0, 6)
        left_shadow.setColor(Qt.black)
        left_panel.setGraphicsEffect(left_shadow)
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(8, 8, 8, 8)
        left_layout.setSpacing(6)

        left_header = QHBoxLayout()
        left_label = QLabel("Блоки")
        left_label.setObjectName("sectionLabel")

        left_header.addWidget(left_label)
        left_header.addStretch()

        self.blocks_list = ClickableListWidget()
        self.blocks_list.setMinimumWidth(250)
        self.blocks_list.itemClicked.connect(self.open_block_from_item)
        self.blocks_list.itemDoubleActivated.connect(self.open_block_from_item)

        self.rename_block_btn = QPushButton("Переименовать блок")
        self.rename_block_btn.clicked.connect(self.rename_block)

        self.delete_block_btn = QPushButton("Удалить блок")
        self.delete_block_btn.setObjectName("dangerButton")
        self.delete_block_btn.clicked.connect(self.delete_block)

        left_layout.addLayout(left_header)
        left_layout.addWidget(self.blocks_list)
        left_layout.addWidget(self.rename_block_btn)
        left_layout.addWidget(self.delete_block_btn)

        # Правая панель
        right_panel = QFrame()
        right_panel.setObjectName("glassPanel")
        right_shadow = QGraphicsDropShadowEffect(self)
        right_shadow.setBlurRadius(22)
        right_shadow.setOffset(0, 6)
        right_shadow.setColor(Qt.black)
        right_panel.setGraphicsEffect(right_shadow)
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(8, 8, 8, 8)
        right_layout.setSpacing(6)

        right_header = QHBoxLayout()
        self.current_block_title = QLabel("Выберите блок")
        self.current_block_title.setObjectName("sectionLabel")

        right_header.addWidget(self.current_block_title)
        right_header.addStretch()

        right_splitter = QSplitter(Qt.Horizontal)

        entry_list_wrap = QWidget()
        entry_list_layout = QVBoxLayout(entry_list_wrap)
        entry_list_layout.setContentsMargins(0, 0, 0, 0)
        entry_list_layout.setSpacing(8)

        entries_label = QLabel("Записи")
        entries_label.setObjectName("sectionLabel")

        self.entries_list = QListWidget()
        self.entries_list.currentItemChanged.connect(self.on_entry_changed)

        entry_list_layout.addWidget(entries_label)
        entry_list_layout.addWidget(self.entries_list)

        editor_wrap = QWidget()
        editor_layout = QVBoxLayout(editor_wrap)
        editor_layout.setContentsMargins(0, 0, 0, 0)
        editor_layout.setSpacing(8)

        editor_title = QLabel("Данные записи")
        editor_title.setObjectName("sectionLabel")

        self.entry_title_input = QLineEdit()
        self.entry_title_input.setPlaceholderText("Title")

        self.entry_value_input = QTextEdit()
        self.entry_value_input.setPlaceholderText("Value")

        self.entry_comment_input = QTextEdit()
        self.entry_comment_input.setPlaceholderText("Comment")

        self.entry_title_input.textChanged.connect(self.autosave_current_entry)
        self.entry_value_input.textChanged.connect(self.autosave_current_entry)
        self.entry_comment_input.textChanged.connect(self.autosave_current_entry)

        editor_layout.addWidget(editor_title)
        editor_layout.addWidget(self.entry_title_input)
        editor_layout.addWidget(self.entry_value_input, 1)
        editor_layout.addWidget(self.entry_comment_input, 1)

        right_splitter.addWidget(entry_list_wrap)
        right_splitter.addWidget(editor_wrap)
        entry_list_wrap.setMinimumWidth(280)
        editor_wrap.setMinimumWidth(520)
        right_splitter.setSizes([300, 760])

        right_layout.addLayout(right_header)
        right_layout.addWidget(right_splitter)

        splitter.addWidget(left_panel)
        splitter.addWidget(right_panel)
        left_panel.setMinimumWidth(320)
        splitter.setSizes([360, 900])

        layout.addWidget(splitter)
        return page

    # ====================== ЛОГИКА ======================
    def show_projects_page(self) -> None:
        self.stack.setCurrentWidget(self.projects_page)
        self.refresh_projects_list()

    def show_project_page(self) -> None:
        self.stack.setCurrentWidget(self.project_page)
        self.refresh_project_view()

    def go_back_to_projects(self) -> None:
        self.current_project_id = None
        self.current_block_id = None
        self.current_entry_id = None
        self.show_projects_page()

    def refresh_projects_list(self) -> None:
        self.projects_list.clear()
        projects = self.data_manager.get_projects()
        query = self.current_search()

        filtered_projects = [p for p in projects if self.data_manager.project_matches_search(p, query)]

        for project in filtered_projects:
            item = QListWidgetItem(project["name"])
            item.setData(Qt.UserRole, project["id"])
            self.projects_list.addItem(item)

        if filtered_projects:
            if self.current_project_id not in [p["id"] for p in filtered_projects]:
                self.current_project_id = filtered_projects[0]["id"]
            self.select_project_item(self.current_project_id)
        else:
            self.current_project_id = None

    def select_project_item(self, project_id: Optional[str]) -> None:
        if not project_id:
            return
        for i in range(self.projects_list.count()):
            item = self.projects_list.item(i)
            if item.data(Qt.UserRole) == project_id:
                self.projects_list.setCurrentItem(item)
                return

    def select_project_from_item(self, item: QListWidgetItem) -> None:
        self.current_project_id = item.data(Qt.UserRole)

    def open_project_from_item(self, item: QListWidgetItem) -> None:
        self.current_project_id = item.data(Qt.UserRole)
        self.current_block_id = None
        self.current_entry_id = None
        self.show_project_page()

    def create_project(self) -> None:
        try:
            dialog = TextInputDialog("Создать проект", "Название проекта:", parent=self, ok_text="Создать")
            if dialog.exec() != TextInputDialog.DialogCode.Accepted:
                return

            name = dialog.get_value()
            if not name:
                self.show_error("Ошибка", "Название проекта не может быть пустым.")
                return

            project = self.data_manager.create_project(name)
            self.current_project_id = project["id"]
            self.refresh_projects_list()
        except Exception:
            logger.exception("Failed to create project")
            self.show_error("Ошибка", "Не удалось создать проект. Смотри project_keeper.log")

    def refresh_project_header(self) -> None:
        project = self.data_manager.get_project(self.current_project_id) if self.current_project_id else None
        self.project_title.setText(project["name"] if project else "Проект")

    def refresh_blocks_list(self) -> None:
        self.blocks_list.clear()
        if not self.current_project_id:
            return
        project = self.data_manager.get_project(self.current_project_id)
        if not project:
            return

        query = self.current_search()
        visible_blocks = [b for b in project.get("blocks", []) if self.data_manager.block_matches_search(b, query)]

        for block in visible_blocks:
            item = QListWidgetItem(block["name"])
            item.setData(Qt.UserRole, block["id"])
            self.blocks_list.addItem(item)

        if visible_blocks:
            if self.current_block_id not in [b["id"] for b in visible_blocks]:
                self.current_block_id = visible_blocks[0]["id"]
            self.select_block_item(self.current_block_id)
        else:
            self.current_block_id = None
            self.current_entry_id = None

    def select_block_item(self, block_id: Optional[str]) -> None:
        if not block_id:
            return
        for i in range(self.blocks_list.count()):
            item = self.blocks_list.item(i)
            if item.data(Qt.UserRole) == block_id:
                self.blocks_list.setCurrentItem(item)
                break

    def create_block(self) -> None:
        if not self.current_project_id:
            return

        dialog = TextInputDialog("Создать блок", "Название блока:", parent=self, ok_text="Создать")
        if dialog.exec() != TextInputDialog.DialogCode.Accepted:
            return

        block_name = dialog.get_value()
        if not block_name:
            self.show_error("Ошибка", "Название блока не может быть пустым.")
            return

        block = self.data_manager.create_block(self.current_project_id, block_name)
        if not block:
            return

        self.current_block_id = block["id"]
        self.current_entry_id = None
        self.refresh_project_view()

    def open_block_from_item(self, item: QListWidgetItem) -> None:
        self.current_block_id = item.data(Qt.UserRole)
        self.current_entry_id = None
        self.refresh_entries_list()
        self.refresh_entry_editor()

    def rename_project(self) -> None:
        if not self.current_project_id:
            return

        project = self.data_manager.get_project(self.current_project_id)
        if not project:
            return

        dialog = TextInputDialog(
            "Переименовать проект",
            "Новое название проекта:",
            default_value=project["name"],
            parent=self,
            ok_text="Сохранить",
        )
        if dialog.exec() != TextInputDialog.DialogCode.Accepted:
            return

        new_name = dialog.get_value()
        if not new_name:
            return

        self.data_manager.rename_project(self.current_project_id, new_name)
        self.refresh_project_header()

    def delete_project(self) -> None:
        if not self.current_project_id:
            return

        project = self.data_manager.get_project(self.current_project_id)
        if not project:
            return

        answer = QMessageBox.question(
            self,
            "Удалить проект",
            f"Удалить проект «{project['name']}»?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return

        self.data_manager.delete_project(self.current_project_id)
        self.go_back_to_projects()

    def rename_block(self) -> None:
        if not self.current_project_id or not self.current_block_id:
            return

        block = self.data_manager.get_block(self.current_project_id, self.current_block_id)
        if not block:
            return

        dialog = TextInputDialog(
            "Переименовать блок",
            "Новое название блока:",
            default_value=block["name"],
            parent=self,
            ok_text="Сохранить",
        )
        if dialog.exec() != TextInputDialog.DialogCode.Accepted:
            return

        new_name = dialog.get_value()
        if not new_name:
            return

        self.data_manager.rename_block(self.current_project_id, self.current_block_id, new_name)
        self.refresh_project_view()

    def delete_block(self) -> None:
        if not self.current_project_id or not self.current_block_id:
            return

        block = self.data_manager.get_block(self.current_project_id, self.current_block_id)
        if not block:
            return

        answer = QMessageBox.question(
            self,
            "Удалить блок",
            f"Удалить блок «{block['name']}»?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return

        self.data_manager.delete_block(self.current_project_id, self.current_block_id)
        self.current_block_id = None
        self.current_entry_id = None
        self.refresh_project_view()

    def refresh_entries_list(self) -> None:
        self.entries_list.clear()

        if not self.current_project_id or not self.current_block_id:
            self.current_block_title.setText("Выберите блок")
            self.current_entry_id = None
            return

        block = self.data_manager.get_block(self.current_project_id, self.current_block_id)
        if not block:
            self.current_block_title.setText("Выберите блок")
            self.current_entry_id = None
            return

        self.current_block_title.setText(block["name"])

        query = self.current_search()
        visible_entries = [e for e in block.get("entries", []) if self.data_manager.entry_matches_search(e, query)]

        for entry in visible_entries:
            title = entry["title"] if entry["title"].strip() else "(без названия)"
            item = QListWidgetItem(title)
            item.setData(Qt.UserRole, entry["id"])
            self.entries_list.addItem(item)

        if visible_entries:
            if self.current_entry_id not in [e["id"] for e in visible_entries]:
                self.current_entry_id = visible_entries[0]["id"]
            self.select_entry_item(self.current_entry_id)
        else:
            self.current_entry_id = None

    def select_entry_item(self, entry_id: Optional[str]) -> None:
        if not entry_id:
            return
        for i in range(self.entries_list.count()):
            item = self.entries_list.item(i)
            if item.data(Qt.UserRole) == entry_id:
                self.entries_list.setCurrentItem(item)
                break

    def create_entry(self) -> None:
        if not self.current_project_id or not self.current_block_id:
            return

        entry = self.data_manager.create_entry(self.current_project_id, self.current_block_id, "Новая запись")
        if not entry:
            return

        self.current_entry_id = entry["id"]
        self.refresh_entries_list()
        self.refresh_entry_editor()
        self.entry_title_input.setFocus()
        self.entry_title_input.selectAll()

    def delete_entry(self) -> None:
        if not self.current_project_id or not self.current_block_id or not self.current_entry_id:
            return

        answer = QMessageBox.question(
            self,
            "Удалить запись",
            "Удалить выбранную запись?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return

        self.data_manager.delete_entry(self.current_project_id, self.current_block_id, self.current_entry_id)
        self.current_entry_id = None
        self.refresh_entries_list()
        self.refresh_entry_editor()

    def on_entry_changed(self, current: Optional[QListWidgetItem], previous: Optional[QListWidgetItem]) -> None:
        if current is None:
            self.current_entry_id = None
            self.refresh_entry_editor()
            return

        self.current_entry_id = current.data(Qt.UserRole)
        self.refresh_entry_editor()

    def refresh_entry_editor(self) -> None:
        self._ignore_editor_events = True
        try:
            if not self.current_project_id or not self.current_block_id or not self.current_entry_id:
                self.entry_title_input.clear()
                self.entry_value_input.clear()
                self.entry_comment_input.clear()
                self.entry_title_input.setEnabled(False)
                self.entry_value_input.setEnabled(False)
                self.entry_comment_input.setEnabled(False)
                return

            entry = self.data_manager.get_entry(self.current_project_id, self.current_block_id, self.current_entry_id)
            if not entry:
                self.entry_title_input.clear()
                self.entry_value_input.clear()
                self.entry_comment_input.clear()
                self.entry_title_input.setEnabled(False)
                self.entry_value_input.setEnabled(False)
                self.entry_comment_input.setEnabled(False)
                return

            self.entry_title_input.setEnabled(True)
            self.entry_value_input.setEnabled(True)
            self.entry_comment_input.setEnabled(True)

            self.entry_title_input.setText(entry.get("title", ""))
            self.entry_value_input.setPlainText(entry.get("value", ""))
            self.entry_comment_input.setPlainText(entry.get("comment", ""))
        finally:
            self._ignore_editor_events = False

    def autosave_current_entry(self) -> None:
        if self._ignore_editor_events:
            return

        if not self.current_project_id or not self.current_block_id or not self.current_entry_id:
            return

        self.data_manager.update_entry(
            self.current_project_id,
            self.current_block_id,
            self.current_entry_id,
            self.entry_title_input.text(),
            self.entry_value_input.toPlainText(),
            self.entry_comment_input.toPlainText(),
        )
        self.update_entry_title_in_list()

    def update_entry_title_in_list(self) -> None:
        if not self.current_entry_id:
            return

        title = self.entry_title_input.text().strip() or "(без названия)"
        for i in range(self.entries_list.count()):
            item = self.entries_list.item(i)
            if item.data(Qt.UserRole) == self.current_entry_id:
                item.setText(title)
                break

    def refresh_project_view(self) -> None:
        self.refresh_project_header()
        self.refresh_blocks_list()
        self.refresh_entries_list()
        self.refresh_entry_editor()
