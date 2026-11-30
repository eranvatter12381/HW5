import sys
from PySide6.QtCore import Qt, QTimer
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
    QCheckBox,
    QComboBox,
    QMessageBox,
)

from About import AboutWindow
from body import Body
from graphwindow import GraphWindow

MATERIALS = {
    "ידני": None,
    "מים": 4186.0,
    "עץ": 1700.0,
    "אלומיניום": 900.0,
    "פלדה / ברזל": 450.0,
    "נחושת": 385.0,
    "זהב": 129.0,
}

class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()

        self.about_window = AboutWindow()
        self.graph_window = GraphWindow(self)

        self.body1 = None
        self.body2 = None
        self.dt = 0.1  
        self.current_time = 0.0
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []
        self.anim_step = 0

        self.timer = QTimer(self)
        self.timer.setInterval(int(self.dt * 1000))
        self.timer.timeout.connect(self.timer_method)

        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("סימולציית מעבר חום")
        self.resize(880, 580)

        main_layout = QVBoxLayout()
        title_label = QLabel("סימולציית מעבר חום בין שני גופים")
        title_label.setObjectName("main_title")
        title_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title_label)

        bodies_layout = QHBoxLayout()

        body1_group = QGroupBox("גוף 1")
        body1_layout = QVBoxLayout()

        self.body1_box = QLabel()
        self.body1_box.setObjectName("body1_box")
        self.body1_box.setAlignment(Qt.AlignCenter)
        self.temp1_slider = QSlider(Qt.Horizontal)
        self.temp1_slider.setRange(0, 200)
        self.temp1_slider.setValue(150)
        self.temp1_slider.valueChanged.connect(self.left_temperature_changed)
        self.mass1_spin = QDoubleSpinBox()
        self.mass1_spin.setRange(0.1, 10000.0)
        self.mass1_spin.setValue(10.0)
        self.mass1_spin.setSuffix(" kg")
        self.c1_spin = QDoubleSpinBox()
        self.c1_spin.setRange(0.01, 10000.0)
        self.c1_spin.setValue(1.0)
        self.c1_spin.setSuffix(" J/(kg·°C)")
        self.c1_spin.valueChanged.connect(self.c1_manual_changed)

        self.material1_combo = QComboBox()
        self.material1_combo.addItems(MATERIALS.keys())
        self.material1_combo.currentTextChanged.connect(self.material1_changed)

        self.heater1_spin = QDoubleSpinBox()
        self.heater1_spin.setRange(0.0, 10000.0)
        self.heater1_spin.setValue(0.0)
        self.heater1_spin.setSingleStep(10.0)
        self.heater1_spin.setSuffix(" W")

        body1_layout.addWidget(self.body1_box)
        body1_layout.addWidget(QLabel("טמפרטורה:"))
        body1_layout.addWidget(self.temp1_slider)
        body1_layout.addWidget(QLabel("מסה (m1):"))
        body1_layout.addWidget(self.mass1_spin)
        body1_layout.addWidget(QLabel("קיבול חום (c1):"))
        body1_layout.addWidget(self.c1_spin)
        body1_layout.addWidget(QLabel("סוג חומר:"))
        body1_layout.addWidget(self.material1_combo)
        body1_layout.addWidget(QLabel("גוף חימום (P1):"))
        body1_layout.addWidget(self.heater1_spin)

        body1_group.setLayout(body1_layout)
        middle_layout = QVBoxLayout()
        middle_layout.addStretch()
        self.flow_label = QLabel("▶  ▶  ▶")
        self.flow_label.setObjectName("flow_label")
        self.flow_label.setAlignment(Qt.AlignCenter)

        self.flux_label = QLabel("שטף חום: 0.0 W\nזמן: 0.0 s")
        self.flux_label.setObjectName("flux_label")
        self.flux_label.setAlignment(Qt.AlignCenter)

        middle_layout.addWidget(self.flow_label)
        middle_layout.addWidget(self.flux_label)
        middle_layout.addSpacing(15)
        sigma_label = QLabel("מקדם מעבר חום (σ):")
        sigma_label.setAlignment(Qt.AlignCenter)
        self.sigma_spin = QDoubleSpinBox()
        self.sigma_spin.setRange(0.01, 10000.0)
        self.sigma_spin.setValue(1.0)
        self.sigma_spin.setSuffix(" W/°C")
        middle_layout.addWidget(sigma_label)
        middle_layout.addWidget(self.sigma_spin)
        self.auto_stop_checkbox = QCheckBox("עצירה אוטומטית\nבשיווי משקל")
        self.auto_stop_checkbox.setChecked(True)
        middle_layout.addSpacing(15)
        middle_layout.addWidget(self.auto_stop_checkbox, alignment=Qt.AlignCenter)

        middle_layout.addStretch()

        body2_group = QGroupBox("גוף 2")
        body2_layout = QVBoxLayout()
        self.body2_box = QLabel()
        self.body2_box.setObjectName("body2_box")
        self.body2_box.setAlignment(Qt.AlignCenter)
        self.temp2_slider = QSlider(Qt.Horizontal)
        self.temp2_slider.setRange(0, 200)
        self.temp2_slider.setValue(20)
        self.temp2_slider.valueChanged.connect(self.right_temperature_changed)
        self.mass2_spin = QDoubleSpinBox()
        self.mass2_spin.setRange(0.1, 10000.0)
        self.mass2_spin.setValue(10.0)
        self.mass2_spin.setSuffix(" kg")
        self.c2_spin = QDoubleSpinBox()
        self.c2_spin.setRange(0.01, 10000.0)
        self.c2_spin.setValue(1.0)
        self.c2_spin.setSuffix(" J/(kg·°C)")
        self.material2_combo = QComboBox()
        self.material2_combo.addItems(MATERIALS.keys())
        self.material2_combo.currentTextChanged.connect(self.material2_changed)
        self.heater2_spin = QDoubleSpinBox()
        self.heater2_spin.setRange(0.0, 10000.0)
        self.heater2_spin.setValue(0.0)
        self.heater2_spin.setSingleStep(10.0)
        self.heater2_spin.setSuffix(" W")
        body2_layout.addWidget(self.body2_box)
        body2_layout.addWidget(QLabel("טמפרטורה:"))
        body2_layout.addWidget(self.temp2_slider)
        body2_layout.addWidget(QLabel("מסה (m2):"))
        body2_layout.addWidget(self.mass2_spin)
        body2_layout.addWidget(QLabel("קיבול חום (c2):"))
        body2_layout.addWidget(self.c2_spin)
        body2_layout.addWidget(QLabel("סוג חומר:"))
        body2_layout.addWidget(self.material2_combo)
        body2_layout.addWidget(QLabel("גוף חימום (P2):"))
        body2_layout.addWidget(self.heater2_spin)
        body2_group.setLayout(body2_layout)
        bodies_layout.addWidget(body1_group)
        bodies_layout.addLayout(middle_layout)
        bodies_layout.addWidget(body2_group)

        buttons_layout = QHBoxLayout()
        self.start_btn = QPushButton("הפעל")
        self.start_btn.setObjectName("start_btn")
        self.start_btn.setCheckable(True)
        self.start_btn.clicked.connect(self.start_stop_button_method)
        self.graphs_btn = QPushButton("גרפים")
        self.graphs_btn.clicked.connect(self.open_graph_window)
        self.about_btn = QPushButton("About")
        self.about_btn.clicked.connect(self.open_about_window)
        buttons_layout.addWidget(self.start_btn)
        buttons_layout.addWidget(self.graphs_btn)
        buttons_layout.addWidget(self.about_btn)

        main_layout.addLayout(bodies_layout)
        main_layout.addLayout(buttons_layout)
        self.setLayout(main_layout)

        self.left_temperature_changed()
        self.right_temperature_changed()
    def update_body_visual(self, label, temp):
        red = max(0, min(255, int((temp / 200) * 255)))
        dark_red = max(0, red - 45)
        label.setText(f"{temp:.1f} °C")
        label.setStyleSheet(
            f"background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, "
            f"stop:0 rgb({red}, 0, 0), stop:1 rgb({dark_red}, 0, 0));"
            f"border: 2px solid rgb({min(255, red + 40)}, 35, 35);"
        )

    def update_flow_animation(self, t1, t2, heat_flux=0.0, running=False):
        if abs(t1 - t2) < 0.05:
            self.flow_label.setText("⚖ שיווי משקל")
            self.flow_label.setStyleSheet("color: #16a34a;")
        elif t1 > t2:
            frames = ["▶  ·  ·", "▶  ▶  ·", "·  ▶  ▶", "·  ·  ▶"]
            text = frames[self.anim_step % len(frames)] if running else "▶  ▶  ▶"
            self.flow_label.setText(text)
            self.flow_label.setStyleSheet("color: #dc2626;")
        else:
            frames = ["·  ·  ◀", "·  ◀  ◀", "◀  ◀  ·", "◀  ·  ·"]
            text = frames[self.anim_step % len(frames)] if running else "◀  ◀  ◀"
            self.flow_label.setText(text)
            self.flow_label.setStyleSheet("color: #dc2626;")

        self.flux_label.setText(
            f"שטף חום: {abs(heat_flux):.1f} W\nזמן: {self.current_time:.1f} s"
        )

    def left_temperature_changed(self):
        temp1 = self.temp1_slider.value()
        self.update_body_visual(self.body1_box, temp1)
        self.update_flow_animation(temp1, self.temp2_slider.value())

    def right_temperature_changed(self):
        temp2 = self.temp2_slider.value()
        self.update_body_visual(self.body2_box, temp2)
        self.update_flow_animation(self.temp1_slider.value(), temp2)

    
    def material1_changed(self, material_name):
        heat_cap = MATERIALS.get(material_name)
        if heat_cap is not None:
            self.c1_spin.blockSignals(True)
            self.c1_spin.setValue(heat_cap)
            self.c1_spin.blockSignals(False)
    def material2_changed(self, material_name):
        heat_cap = MATERIALS.get(material_name)
        if heat_cap is not None:
            self.c2_spin.blockSignals(True)
            self.c2_spin.setValue(heat_cap)
            self.c2_spin.blockSignals(False)
    def c1_manual_changed(self):
        self.material1_combo.blockSignals(True)
        self.material1_combo.setCurrentText("ידני")
        self.material1_combo.blockSignals(False)
    def c2_manual_changed(self):
        self.material2_combo.blockSignals(True)
        self.material2_combo.setCurrentText("ידני")
        self.material2_combo.blockSignals(False)

    def start_stop_button_method(self):
        if self.start_btn.isChecked():
            self.body1 = Body(
                self.mass1_spin.value(),
                self.c1_spin.value(),
                self.temp1_slider.value(),
            )
            self.body2 = Body(
                self.mass2_spin.value(),
                self.c2_spin.value(),
                self.temp2_slider.value(),
            )
            self.current_time = 0.0
            self.time_history = [0.0]
            self.body1_temp_history = [self.body1.temperature]
            self.body2_temp_history = [self.body2.temperature]
            self.start_btn.setText("עצור")
            self.timer.start()
        else:
            self.timer.stop()
            self.start_btn.setText("הפעל")

    def timer_method(self):
        sigma = self.sigma_spin.value()
        p1 = self.heater1_spin.value()
        p2 = self.heater2_spin.value()
        t1 = self.body1.temperature
        t2 = self.body2.temperature
        i1 = sigma * (t2 - t1)
        i2 = sigma * (t1 - t2)
        dq1 = (i1 + p1) * self.dt
        dq2 = (i2 + p2) * self.dt
        new_t1 = self.body1.add_heat(dq1)
        new_t2 = self.body2.add_heat(dq2)
        self.current_time += self.dt
        self.time_history.append(self.current_time)
        self.body1_temp_history.append(new_t1)
        self.body2_temp_history.append(new_t2)

        self.update_body_visual(self.body1_box, new_t1)
        self.update_body_visual(self.body2_box, new_t2)
        self.anim_step += 1
        self.update_flow_animation(new_t1, new_t2, i2, running=True)

        self.temp1_slider.blockSignals(True)
        self.temp1_slider.setValue(round(new_t1))
        self.temp1_slider.blockSignals(False)
        self.temp2_slider.blockSignals(True)
        self.temp2_slider.setValue(round(new_t2))
        self.temp2_slider.blockSignals(False)
        if self.auto_stop_checkbox.isChecked() and abs(new_t1 - new_t2) < 0.05:
            self.timer.stop()
            self.start_btn.setChecked(False)
            self.start_btn.setText("הפעל")
            QMessageBox.information(
                self,
                "שיווי משקל תרמי",
                f"הגופים הגיעו לשיווי משקל בטמפרטורה של {new_t1:.1f} °C\n"
                f"לאחר {self.current_time:.1f} שניות.",
            )


    def open_graph_window(self):
        self.graph_window.show()
    def open_about_window(self):
        self.about_window.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    with open("style.qss", "r", encoding="utf-8") as f:
        app.setStyleSheet(f.read())
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())