from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QIcon, QPainter
from PySide6.QtWidgets import QApplication, QMenu, QSystemTrayIcon, QWidget

from ..platform import select_adapter
from .role import Role


class Pet(QWidget):
    def __init__(self, role: Role, adapter=None):
        super().__init__()
        self.role = role
        adapter = select_adapter() if adapter is None else adapter
        flags = adapter.WINDOW_TYPE | Qt.WindowType.FramelessWindowHint
        if role.topmost:
            flags |= Qt.WindowType.WindowStaysOnTopHint
        self.setWindowFlags(flags)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setWindowTitle(role.name)
        first_frame = role.actions["idle"].frames[0]
        self.setFixedSize(first_frame.size())
        icon = QIcon(first_frame)
        self.setWindowIcon(icon)

        self.press = None
        self.origin = None
        self.dragging = False
        self.action = "idle"
        self.frame_index = 0
        self.timer = QTimer(self, singleShot=True)
        self.timer.timeout.connect(self.next_frame)

        self.menu = QMenu(self)
        self.tray = None
        if role.tray and QSystemTrayIcon.isSystemTrayAvailable():
            self.menu.addAction("隐藏桌宠", self.hide)
            self.tray_menu = QMenu(self)
            self.tray_menu.addAction("显示桌宠", self.show)
            self.tray_menu.addAction("隐藏桌宠", self.hide)
            if role.click_through_control:
                click_through = self.tray_menu.addAction("鼠标穿透")
                click_through.setCheckable(True)
                click_through.toggled.connect(self.set_click_through)
            self.tray_menu.addSeparator()
            self.tray_menu.addAction("退出", self.close)
            self.tray = QSystemTrayIcon(icon, self)
            self.tray.setToolTip(role.name)
            self.tray.setContextMenu(self.tray_menu)
            self.tray.show()
        self.menu.addAction("退出", self.close)
        app = QApplication.instance()
        app.screenRemoved.connect(self.ensure_visible)
        self.move_to_work_area()

    def set_click_through(self, enabled):
        position = self.pos()
        visible = self.isVisible()
        self.setWindowFlag(Qt.WindowType.WindowTransparentForInput, enabled)
        self.move(position)
        if visible:
            self.show()

    def move_to_work_area(self):
        area = QApplication.primaryScreen().availableGeometry()
        self.move(
            max(area.left(), area.right() - self.width() - 24),
            max(area.top(), area.bottom() - self.height() - 24),
        )

    def ensure_visible(self, removed_screen):
        if not any(screen.availableGeometry().intersects(self.frameGeometry())
                   for screen in QApplication.screens()):
            self.move_to_work_area()

    def play(self, action):
        self.timer.stop()
        self.action = action
        self.frame_index = 0
        self.schedule_frame()

    def schedule_frame(self):
        clip = self.role.actions[self.action]
        self.update()
        if self.isVisible() and (not clip.loop or len(clip.frames) > 1):
            self.timer.start(clip.durations[self.frame_index])

    def next_frame(self):
        clip = self.role.actions[self.action]
        self.frame_index += 1
        if self.frame_index == len(clip.frames):
            self.play(self.action if clip.loop else "idle")
            return
        self.schedule_frame()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.drawPixmap(0, 0, self.role.actions[self.action].frames[self.frame_index])

    def showEvent(self, event):
        super().showEvent(event)
        self.play("idle")

    def hideEvent(self, event):
        self.timer.stop()
        self.press = None
        self.dragging = False
        super().hideEvent(event)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.press = event.globalPosition()
            self.origin = self.pos()
            self.dragging = False
            event.accept()
            return
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self.press is None or not event.buttons() & Qt.MouseButton.LeftButton:
            super().mouseMoveEvent(event)
            return
        delta = event.globalPosition() - self.press
        if not self.dragging and delta.manhattanLength() >= QApplication.startDragDistance():
            self.dragging = True
            self.play("idle")
            self.timer.stop()
        if self.dragging:
            self.move(self.origin + delta.toPoint())
        event.accept()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and self.press is not None:
            if self.dragging:
                self.play("idle")
            elif "click" in self.role.events:
                self.play(self.role.events["click"])
            self.press = None
            self.dragging = False
            event.accept()
            return
        super().mouseReleaseEvent(event)

    def contextMenuEvent(self, event):
        self.menu.popup(event.globalPos())
        event.accept()

    def closeEvent(self, event):
        self.timer.stop()
        if self.tray is not None:
            self.tray.hide()
        super().closeEvent(event)
        QApplication.quit()
