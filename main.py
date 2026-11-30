import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QDoubleSpinBox,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)
from About import AboutWindow
from graphwindow import GraphWindow
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("סימולציית מעבר חום")
        self.resize(800, 450)
        main_layout = QVBoxLayout()
        bodies_layout = QHBoxLayout()

        body1_group = QGroupBox("גוף 1")
        body1_layout = QVBoxLayout()
        self.body1_box = QLabel("100.0 °C")
        self.body1_box.setObjectName("body1_box")
        self.body1_box.setAlignment(Qt.AlignCenter)
        self.temp1_slider = QSlider(Qt.Horizontal)
        self.temp1_slider.setRange(0, 300)
        self.temp1_slider.setValue(100)
        self.mass1_spin = QDoubleSpinBox()
        self.mass1_spin.setRange(0.1, 10000.0)
        self.mass1_spin.setValue(10.0)
        self.mass1_spin.setSuffix(" kg")
        self.c1_spin = QDoubleSpinBox()
        self.c1_spin.setRange(0.01, 10000.0)
        self.c1_spin.setValue(1.0)
        self.c1_spin.setSuffix(" J/(kg·°C)")
        body1_layout.addWidget(self.body1_box)
        body1_layout.addWidget(QLabel("טמפרטורה:"))
        body1_layout.addWidget(self.temp1_slider)
        body1_layout.addWidget(QLabel("מסה (m1):"))
        body1_layout.addWidget(self.mass1_spin)
        body1_layout.addWidget(QLabel("קיבול חום (c1):"))
        body1_layout.addWidget(self.c1_spin)
        body1_group.setLayout(body1_layout)

        middle_layout = QVBoxLayout()
        middle_layout.addStretch()
        sigma_label = QLabel("מקדם מעבר חום (σ):")
        sigma_label.setAlignment(Qt.AlignCenter)
        self.sigma_spin = QDoubleSpinBox()
        self.sigma_spin.setRange(0.0, 1000.0)
        self.sigma_spin.setValue(1.0)
        middle_layout.addWidget(sigma_label)
        middle_layout.addWidget(self.sigma_spin)
        middle_layout.addStretch()

        body2_group = QGroupBox("גוף 2")
        body2_layout = QVBoxLayout()
        self.body2_box = QLabel("20.0 °C")
        self.body2_box.setObjectName("body2_box")
        self.body2_box.setAlignment(Qt.AlignCenter)
        self.temp2_slider = QSlider(Qt.Horizontal)
        self.temp2_slider.setRange(0, 300)
        self.temp2_slider.setValue(20)
        self.mass2_spin = QDoubleSpinBox()
        self.mass2_spin.setRange(0.1, 10000.0)
        self.mass2_spin.setValue(10.0)
        self.mass2_spin.setSuffix(" kg")
        self.c2_spin = QDoubleSpinBox()
        self.c2_spin.setRange(0.01, 10000.0)
        self.c2_spin.setValue(1.0)
        self.c2_spin.setSuffix(" J/(kg·°C)")
        body2_layout.addWidget(self.body2_box)
        body2_layout.addWidget(QLabel("טמפרטורה:"))
        body2_layout.addWidget(self.temp2_slider)
        body2_layout.addWidget(QLabel("מסה (m2):"))
        body2_layout.addWidget(self.mass2_spin)
        body2_layout.addWidget(QLabel("קיבול חום (c2):"))
        body2_layout.addWidget(self.c2_spin)
        body2_group.setLayout(body2_layout)
        bodies_layout.addWidget(body1_group)
        bodies_layout.addLayout(middle_layout)
        bodies_layout.addWidget(body2_group)

        buttons_layout = QHBoxLayout()
        self.start_btn = QPushButton("הפעל / עצור")
        self.start_btn.setObjectName("start_btn")
        self.start_btn.setCheckable(True)  # כפתור Toggle
        self.graphs_btn = QPushButton("גרפים")
        self.about_btn = QPushButton("About")
        buttons_layout.addWidget(self.start_btn)
        buttons_layout.addWidget(self.graphs_btn)
        buttons_layout.addWidget(self.about_btn)

        main_layout.addLayout(bodies_layout)
        main_layout.addLayout(buttons_layout)
        self.setLayout(main_layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    with open("style.qss", "r", encoding="utf-8") as f:
        app.setStyleSheet(f.read())
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
    self.about_window = AboutWindow()
    self.graph_window = GraphWindow(self)
    self.about_btn.clicked.connect(self.about_window.show)
    self.graphs_btn.clicked.connect(self.graph_window.show)