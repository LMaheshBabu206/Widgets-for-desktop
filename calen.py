import sys
import calendar
from datetime import datetime

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout,
    QGridLayout,
    QHBoxLayout,
)

from PyQt6.QtCore import (
    Qt,
)

from PyQt6.QtGui import (
    QFont,
)


# =========================================
# CALENDAR WIDGET
# =========================================
class CalendarWidget(QWidget):

    def __init__(self):
        super().__init__()

        # =====================================
        # WINDOW
        # =====================================
        self.resize(320, 360)

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.Tool
        )

        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )

        # =====================================
        # MAIN PANEL
        # =====================================
        self.panel = QWidget()

        self.panel.setStyleSheet("""
            QWidget {
                background: rgba(12,12,18,150);
                border-radius: 24px;
                border: 1px solid rgba(255,255,255,0.12);
            }
        """)

        # =====================================
        # MAIN LAYOUT
        # =====================================
        panel_layout = QVBoxLayout()

        panel_layout.setContentsMargins(
            18,
            18,
            18,
            18
        )

        panel_layout.setSpacing(14)

        # =====================================
        # HEADER
        # =====================================
        now = datetime.now()

        month_year = now.strftime(
            "%B %Y"
        )

        self.header = QLabel(month_year)

        self.header.setFont(
            QFont("Segoe UI", 16, QFont.Weight.Bold)
        )

        self.header.setStyleSheet("""
            color: white;
            background: transparent;
            border: none;
        """)

        self.header.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        panel_layout.addWidget(self.header)

        # =====================================
        # DAYS HEADER
        # =====================================
        days_layout = QGridLayout()

        days_layout.setSpacing(8)

        days = [
            "Mon",
            "Tue",
            "Wed",
            "Thu",
            "Fri",
            "Sat",
            "Sun"
        ]

        for i, day in enumerate(days):

            label = QLabel(day)

            label.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            label.setFont(
                QFont("Segoe UI", 9)
            )

            label.setStyleSheet("""
                color: rgba(255,255,255,0.55);
                background: transparent;
            """)

            days_layout.addWidget(
                label,
                0,
                i
            )

        # =====================================
        # CALENDAR GRID
        # =====================================
        cal = calendar.monthcalendar(
            now.year,
            now.month
        )

        today = now.day

        for row, week in enumerate(cal):

            for col, day in enumerate(week):

                if day == 0:
                    continue

                day_label = QLabel(str(day))

                day_label.setAlignment(
                    Qt.AlignmentFlag.AlignCenter
                )

                day_label.setFixedSize(
                    34,
                    34
                )

                day_label.setFont(
                    QFont("Segoe UI", 10)
                )

                # =================================
                # TODAY STYLE
                # =================================
                if day == today:

                    day_label.setStyleSheet("""
                        background: rgba(255,255,255,0.18);
                        color: white;
                        border-radius: 17px;
                        border: 1px solid rgba(255,255,255,0.15);
                    """)

                else:

                    day_label.setStyleSheet("""
                        background: transparent;
                        color: rgba(255,255,255,0.85);
                        border-radius: 17px;
                    """)

                days_layout.addWidget(
                    day_label,
                    row + 1,
                    col
                )

        panel_layout.addLayout(days_layout)

        self.panel.setLayout(panel_layout)

        # =====================================
        # ROOT LAYOUT
        # =====================================
        root_layout = QVBoxLayout()

        root_layout.setContentsMargins(
            0,
            0,
            0,
            0
        )

        root_layout.addWidget(self.panel)

        self.setLayout(root_layout)

        # =====================================
        # POSITION
        # =====================================
        screen = QApplication.primaryScreen().geometry()

        self.move(
            screen.width() - 360,
            120
        )

        # =====================================
        # DRAGGING
        # =====================================
        self.old_pos = None

    # =========================================
    # DRAGGING
    # =========================================
    def mousePressEvent(self, event):

        self.old_pos = (
            event.globalPosition().toPoint()
        )

    def mouseMoveEvent(self, event):

        if self.old_pos is not None:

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

    def mouseReleaseEvent(self, event):

        self.old_pos = None


# =========================================
# RUN APP
# =========================================
app = QApplication(sys.argv)

window = CalendarWidget()

window.show()

sys.exit(app.exec())