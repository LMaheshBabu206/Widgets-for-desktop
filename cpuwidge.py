import sys
import psutil

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
)

from PyQt6.QtCore import (
    Qt,
    QRectF,
    QTimer,
)

from PyQt6.QtGui import (
    QColor,
    QPainter,
    QPen,
    QFont,
)


# =========================================
# RING COMPONENT
# =========================================
class RingWidget(QWidget):

    def __init__(self, title, color):
        super().__init__()

        self.value = 50
        self.title = title
        self.color = QColor(color)

        # Better Size For Text Visibility
        self.setMinimumSize(120, 140)

        # Layout
        layout = QVBoxLayout()

        layout.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # Percentage
        self.percent = QLabel("50%")

        self.percent.setFont(
            QFont("Segoe UI", 16, QFont.Weight.Bold)
        )

        self.percent.setStyleSheet("""
            color: white;
            background: transparent;
            border: none;
        """)

        self.percent.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # Title
        self.label = QLabel(title)

        self.label.setFont(
            QFont("Segoe UI", 10)
        )

        self.label.setStyleSheet(f"""
            color: {color};
            background: transparent;
            border: none;
        """)

        self.label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        layout.addStretch()

        layout.addWidget(self.percent)

        layout.addSpacing(28)

        layout.addWidget(self.label)

        layout.addStretch()

        self.setLayout(layout)

    # =====================================
    # UPDATE VALUE
    # =====================================
    def setValue(self, value):

        self.value = value

        self.percent.setText(f"{value}%")

        self.update()

    # =====================================
    # DRAW RING
    # =====================================
    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        # Responsive Ring Size
        size = min(
            self.width(),
            self.height()
        ) - 50

        x = (self.width() - size) / 2
        y = 5

        rect = QRectF(
            x,
            y,
            size,
            size
        )

        # Dynamic Thickness
        ring_thickness = max(
            4,
            size // 12
        )

        # Background Ring
        pen = QPen(
            QColor(60, 60, 70),
            ring_thickness
        )

        painter.setPen(pen)

        painter.drawArc(
            rect,
            0,
            360 * 16
        )

        # Progress Ring
        pen = QPen(
            self.color,
            ring_thickness
        )

        pen.setCapStyle(
            Qt.PenCapStyle.RoundCap
        )

        painter.setPen(pen)

        angle = int(
            (self.value / 100) * 360
        )

        painter.drawArc(
            rect,
            90 * 16,
            -angle * 16
        )


# =========================================
# MAIN DASHBOARD
# =========================================
class Dashboard(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Desktop Widget")

        # Window Size
        self.resize(480, 130)

        self.setMinimumSize(300, 100)

        # Frameless Resizable Window
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.Tool
            | Qt.WindowType.WindowStaysOnBottomHint
        )

        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )

        # Mouse Tracking
        self.setMouseTracking(True)

        # Bottom Right Position
        screen = QApplication.primaryScreen().geometry()
        self.move(
            screen.width() - 520,
            screen.height() - 180
        )
        # Dragging
        self.old_pos = None

        # Resizing
        self.resizing = False
        self.resize_margin = 12

        # MAIN PANEL
        self.panel = QWidget()

        self.panel.setMouseTracking(True)

        self.panel.setStyleSheet("""
            QWidget {
                background: rgba(20,20,25,120);
                border-radius: 22px;
                border: 1px solid rgba(255,255,255,0.18);
            }
        """)

        # PANEL LAYOUT
        panel_layout = QHBoxLayout()

        panel_layout.setSpacing(2)

        panel_layout.setContentsMargins(
            8,
            8,
            8,
            8
        )

        # COMPONENTS
        self.battery = RingWidget(
            "Battery",
            "#B1C0C0"
        )

        self.storage = RingWidget(
            "Storage",
            "#C2C5CC"
        )

        self.memory = RingWidget(
            "Memory",
            "#C5BDBD"
        )

        self.cpu = RingWidget(
            "CPU",
            "#A6A6A3"
        )

        # ADD COMPONENTS
        panel_layout.addWidget(self.battery)
        panel_layout.addWidget(self.storage)
        panel_layout.addWidget(self.memory)
        panel_layout.addWidget(self.cpu)

        self.panel.setLayout(panel_layout)

        # MAIN LAYOUT
        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(
            0,
            0,
            0,
            0
        )

        main_layout.addWidget(self.panel)

        self.setLayout(main_layout)

        # TIMER
        self.timer = QTimer()

        self.timer.timeout.connect(
            self.update_stats
        )

        self.timer.start(2000)

        self.update_stats()

    # =====================================
    # MOUSE PRESS
    # =====================================
    def mousePressEvent(self, event):

        self.old_pos = event.globalPosition().toPoint()

        x = event.position().x()
        y = event.position().y()

        w = self.width()
        h = self.height()

        # Bottom-right resize area
        if (
            x > w - self.resize_margin
            and y > h - self.resize_margin
        ):
            self.resizing = True

    # =====================================
    # MOUSE MOVE
    # =====================================
    def mouseMoveEvent(self, event):

        pos = event.position()

        # Resize Cursor
        if (
            pos.x() > self.width() - self.resize_margin
            and pos.y() > self.height() - self.resize_margin
        ):
            self.setCursor(
                Qt.CursorShape.SizeFDiagCursor
            )
        else:
            self.setCursor(
                Qt.CursorShape.ArrowCursor
            )

        # Resize Logic
        if self.resizing:

            global_pos = (
                event.globalPosition().toPoint()
            )

            new_width = max(
                self.minimumWidth(),
                global_pos.x() - self.x()
            )

            new_height = max(
                self.minimumHeight(),
                global_pos.y() - self.y()
            )

            self.resize(
                new_width,
                new_height
            )

        # Drag Logic
        elif self.old_pos is not None:

            delta = (
                event.globalPosition().toPoint()
                - self.old_pos
            )

            self.move(
                self.x() + delta.x(),
                self.y() + delta.y()
            )

            self.old_pos = (
                event.globalPosition().toPoint()
            )

    # =====================================
    # MOUSE RELEASE
    # =====================================
    def mouseReleaseEvent(self, event):

        self.old_pos = None

        self.resizing = False

    # =====================================
    # UPDATE STATS
    # =====================================
    def update_stats(self):

        # Battery
        battery = psutil.sensors_battery()

        if battery:
            self.battery.setValue(
                int(battery.percent)
            )

        # Storage
        storage = psutil.disk_usage('/').percent

        self.storage.setValue(
            int(storage)
        )

        # Memory
        ram = psutil.virtual_memory().percent

        self.memory.setValue(
            int(ram)
        )

        # CPU
        cpu = psutil.cpu_percent()

        self.cpu.setValue(
            int(cpu)
        )


# =========================================
# RUN APP
# =========================================
app = QApplication(sys.argv)

window = Dashboard()

window.show()
window.lower()

sys.exit(app.exec())