import sys
import keyboard

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QPushButton,
    QLabel,
    QHBoxLayout,
    QVBoxLayout,
)

from PyQt6.QtCore import (
    Qt,
    QTimer,
)

from PyQt6.QtGui import (
    QFont,
)


# =========================================
# MUSIC CONTROL WIDGET
# =========================================
class MusicWidget(QWidget):

    def __init__(self):
        super().__init__()

        # =====================================
        # WINDOW
        # =====================================
        self.resize(340, 120)

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.Tool
            | Qt.WindowType.WindowStaysOnTopHint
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
                background: rgba(12,12,18,90);
                border-radius: 24px;
                border: 1px solid rgba(255,255,255,0.12);
            }
        """)

        # =====================================
        # TITLE
        # =====================================
        self.title = QLabel(
            "Music Controls"
        )

        self.title.setFont(
            QFont("Segoe UI", 12, QFont.Weight.Bold)
        )

        self.title.setStyleSheet("""
            color: white;
            background: transparent;
            border: none;
        """)

        self.title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # =====================================
        # STATUS
        # =====================================
        self.status = QLabel(
            "Controls Chrome / Spotify / YouTube"
        )

        self.status.setFont(
            QFont("Segoe UI", 9)
        )

        self.status.setStyleSheet("""
            color: rgba(255,255,255,0.55);
            background: transparent;
            border: none;
        """)

        self.status.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # =====================================
        # BUTTONS
        # =====================================
        self.prev_btn = QPushButton("⏮")

        self.play_btn = QPushButton("⏯")

        self.next_btn = QPushButton("⏭")

        # =====================================
        # BUTTON STYLE
        # =====================================
        button_style = """
            QPushButton {
                background: rgba(255,255,255,0.08);
                color: white;
                border: none;
                border-radius: 24px;
                font-size: 20px;
            }

            QPushButton:hover {
                background: rgba(255,255,255,0.18);
            }
        """

        for btn in [
            self.prev_btn,
            self.play_btn,
            self.next_btn
        ]:

            btn.setStyleSheet(button_style)

            btn.setFixedSize(54, 54)

        # =====================================
        # BUTTON EVENTS
        # =====================================
        self.prev_btn.clicked.connect(
            self.previous_music
        )

        self.play_btn.clicked.connect(
            self.play_pause_music
        )

        self.next_btn.clicked.connect(
            self.next_music
        )

        # =====================================
        # BUTTON LAYOUT
        # =====================================
        button_layout = QHBoxLayout()

        button_layout.setSpacing(16)

        button_layout.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        button_layout.addWidget(
            self.prev_btn
        )

        button_layout.addWidget(
            self.play_btn
        )

        button_layout.addWidget(
            self.next_btn
        )

        # =====================================
        # PANEL LAYOUT
        # =====================================
        panel_layout = QVBoxLayout()

        panel_layout.setContentsMargins(
            18,
            16,
            18,
            16
        )

        panel_layout.setSpacing(12)

        panel_layout.addWidget(
            self.title
        )

        panel_layout.addWidget(
            self.status
        )

        panel_layout.addLayout(
            button_layout
        )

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

        root_layout.addWidget(
            self.panel
        )

        self.setLayout(root_layout)

        # =====================================
        # POSITION
        # =====================================
        screen = (
            QApplication.primaryScreen()
            .geometry()
        )

        self.move(
            screen.width() - 390,
            screen.height() - 210
        )

        # =====================================
        # DRAGGING
        # =====================================
        self.old_pos = None

    # =========================================
    # PLAY / PAUSE
    # =========================================
    def play_pause_music(self):

        keyboard.send(
            "play/pause media"
        )

    # =========================================
    # NEXT TRACK
    # =========================================
    def next_music(self):

        keyboard.send(
            "next track"
        )

    # =========================================
    # PREVIOUS TRACK
    # =========================================
    def previous_music(self):

        keyboard.send(
            "previous track"
        )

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

window = MusicWidget()

window.show()

sys.exit(app.exec())