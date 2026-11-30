from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QWidget


class AboutWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("אודות")
        self.setFixedSize(360, 460)
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        card = QFrame()
        card.setObjectName("about_card")
        layout = QVBoxLayout(card)
        layout.setSpacing(10)
        layout.setAlignment(Qt.AlignCenter)

        self.title_label = QLabel("סימולציית מעבר חום")
        self.title_label.setObjectName("about_title")
        self.title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.title_label)

        self.image_label = QLabel()
        pixmap = QPixmap("my_pic.jpg")
        self.image_label.setPixmap(
            pixmap.scaled(150, 150, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        )
        self.image_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.image_label)

        self.name_label = QLabel("מפתח: ערן וטר")
        self.name_label.setObjectName("about_name")
        self.name_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.name_label)
        self.email_label = QLabel("אימייל: eranv@example.com")
        self.email_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.email_label)
        self.linkedin_label = QLabel(
            '<a href="https://linkedin.com" style="color: #2980b9; text-decoration: none;">לעמוד ה-LinkedIn שלי</a>'
        )
        self.linkedin_label.setAlignment(Qt.AlignCenter)
        self.linkedin_label.setOpenExternalLinks(True)
        layout.addWidget(self.linkedin_label)

        # להחליף לקישור של המאגר החדש!
        github_url = "https://github.com/eranvatter12381/HW5"
        self.github_label = QLabel(
            f'<a href="{github_url}" style="color: #2980b9; font-weight: bold; text-decoration: none;">למאגר הקוד ב-GitHub</a>'
        )
        self.github_label.setAlignment(Qt.AlignCenter)
        self.github_label.setOpenExternalLinks(True)
        layout.addWidget(self.github_label)

        main_layout.addWidget(card)
        self.setLayout(main_layout)