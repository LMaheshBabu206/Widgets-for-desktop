import sys
import keyboard
import win32gui

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QHBoxLayout,
    QVBoxLayout,
    QProgressBar,
)

from PyQt6.QtCore import (
    Qt,
    QTimer,
)

from PyQt6.QtGui import (
    QFont,
    QPixmap,
)


# =========================================
# MODERN YOUTUBE MUSIC WIDGET
# =========================================
class MusicWidget(QWidget):

    def __init__(self):
        super().__init__()

        # =====================================
        # WINDOW
        # =====================================
        self.resize(430, 140)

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
                background: rgba(38,38,55,135);
                border-radius: 24px;
                border: 1px solid rgba(255,255,255,0.10);
            }
        """)

        # =====================================
        # ALBUM ART
        # =====================================
        self.album_art = QLabel()

        self.album_art.setFixedSize(72, 72)

        pixmap = QPixmap(72, 72)

        pixmap.fill(Qt.GlobalColor.darkGray)

        self.album_art.setPixmap(pixmap)

        self.album_art.setScaledContents(True)

        self.album_art.setStyleSheet("""
            border-radius: 18px;
            background: rgba(255,255,255,0.08);
        """)

        # =====================================
        # SONG TITLE
        # =====================================
        self.song_title = QLabel(
            "No Media Playing"
        )

        self.song_title.setFont(
            QFont("Segoe UI", 11, QFont.Weight.Bold)
        )

        self.song_title.setStyleSheet("""
            color: white;
            background: transparent;
        """)

        self.song_title.setWordWrap(True)

        # =====================================
        # PLATFORM LABEL
        # =====================================
        self.artist = QLabel(
            "Chrome / YouTube"
        )

        self.artist.setFont(
            QFont("Segoe UI", 9)
        )

        self.artist.setStyleSheet("""
            color: rgba(255,255,255,0.60);
            background: transparent;
        """)

        # =====================================
        # PROGRESS BAR
        # =====================================
        self.progress = QProgressBar()

        self.progress.setRange(0, 100)

        self.progress.setValue(40)

        self.progress.setTextVisible(False)

        self.progress.setFixedHeight(4)

        self.progress.setStyleSheet("""
            QProgressBar {
                background: rgba(255,255,255,0.08);
                border-radius: 2px;
            }

            QProgressBar::chunk {
                background: white;
                border-radius: 2px;
            }
        """)

        # =====================================
        # TIME LABELS
        # =====================================
        self.start_time = QLabel("0:00")

        self.end_time = QLabel("--:--")

        for lbl in [
            self.start_time,
            self.end_time
        ]:

            lbl.setFont(
                QFont("Segoe UI", 7)
            )

            lbl.setStyleSheet("""
                color: rgba(255,255,255,0.45);
                background: transparent;
            """)

        # =====================================
        # TIME LAYOUT
        # =====================================
        time_layout = QHBoxLayout()

        time_layout.addWidget(
            self.start_time
        )

        time_layout.addStretch()

        time_layout.addWidget(
            self.end_time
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
                background: transparent;
                color: white;
                border: none;
                font-size: 18px;
            }

            QPushButton:hover {
                color: rgba(255,255,255,0.75);
            }
        """

        for btn in [
            self.prev_btn,
            self.play_btn,
            self.next_btn
        ]:

            btn.setStyleSheet(button_style)

            btn.setFixedSize(42, 42)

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
        # CONTROLS LAYOUT
        # =====================================
        controls_layout = QHBoxLayout()

        controls_layout.setSpacing(6)

        controls_layout.addWidget(
            self.prev_btn
        )

        controls_layout.addWidget(
            self.play_btn
        )

        controls_layout.addWidget(
            self.next_btn
        )

        # =====================================
        # RIGHT SECTION
        # =====================================
        right_layout = QVBoxLayout()

        right_layout.setSpacing(4)

        right_layout.addWidget(
            self.song_title
        )

        right_layout.addWidget(
            self.artist
        )

        right_layout.addSpacing(3)

        right_layout.addWidget(
            self.progress
        )

        right_layout.addLayout(
            time_layout
        )

        right_layout.addLayout(
            controls_layout
        )

        # =====================================
        # CONTENT LAYOUT
        # =====================================
        content_layout = QHBoxLayout()

        content_layout.setSpacing(14)

        content_layout.addWidget(
            self.album_art
        )

        content_layout.addLayout(
            right_layout
        )

        # =====================================
        # PANEL LAYOUT
        # =====================================
        panel_layout = QVBoxLayout()

        panel_layout.setContentsMargins(
            16,
            14,
            16,
            14
        )

        panel_layout.addLayout(
            content_layout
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
            screen.width() - 480,
            screen.height() - 220
        )

        # =====================================
        # DRAGGING
        # =====================================
        self.old_pos = None

        # =====================================
        # UPDATE TIMER
        # =====================================
        self.media_timer = QTimer()

        self.media_timer.timeout.connect(
            self.get_chrome_title
        )

        self.media_timer.timeout.connect(
            self.animate_progress
        )

        self.media_timer.start(2000)

    # =========================================
    # GET CHROME / YOUTUBE TITLE
    # =========================================
    def get_chrome_title(self):

        window = win32gui.GetForegroundWindow()

        title = win32gui.GetWindowText(
            window
        )

        if "YouTube" in title:

            clean_title = title.replace(
                "- YouTube - Google Chrome",
                ""
            )

            clean_title = clean_title.replace(
                "- YouTube",
                ""
            )

            self.song_title.setText(
                clean_title.strip()
            )

            self.artist.setText(
                "YouTube"
            )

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
    # ANIMATE PROGRESS
    # =========================================
    def animate_progress(self):

        value = self.progress.value()

        value += 1

        if value > 100:
            value = 0

        self.progress.setValue(value)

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