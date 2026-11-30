import csv
import os
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.backends.backend_qtagg import NavigationToolbar2QT as NavigationToolbar
from matplotlib.figure import Figure


class GraphWindow(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.setWindowTitle("גרף טמפרטורות לאורך זמן")
        self.resize(750, 550)

        main_layout = QVBoxLayout()
        controls_layout = QHBoxLayout()
        controls_layout.addWidget(QLabel("בחר גוף לשרטוט:"))
        self.body_combo = QComboBox()
        self.body_combo.addItems(["גוף 1", "גוף 2"])
        self.plot_btn = QPushButton("שרטט")
        self.plot_btn.clicked.connect(self.plot_graph)
        self.clear_btn = QPushButton("נקה גרף")
        self.clear_btn.clicked.connect(self.clear_graph)
        self.export_btn = QPushButton("ייצוא לאקסל (CSV)")
        self.export_btn.clicked.connect(self.export_to_csv)
        controls_layout.addWidget(self.body_combo)
        controls_layout.addWidget(self.plot_btn)
        controls_layout.addWidget(self.clear_btn)
        controls_layout.addWidget(self.export_btn)

        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        self.toolbar = NavigationToolbar(self.canvas, self)
        main_layout.addLayout(controls_layout)
        main_layout.addWidget(self.toolbar)
        main_layout.addWidget(self.canvas)
        self.setLayout(main_layout)
        self.setup_graph()

    def setup_graph(self):
        self.figure.clear()
        self.ax = self.figure.add_subplot(111)
        self.ax.set_title("Temperature vs. Time", fontsize=14, fontweight="bold")
        self.ax.set_xlabel("Time [s]", fontsize=11)
        self.ax.set_ylabel("Temperature [°C]", fontsize=11)
        self.ax.grid(True, linestyle="--", alpha=0.6)
        self.ax.spines["top"].set_visible(False)
        self.ax.spines["right"].set_visible(False)
        self.canvas.draw()
    def plot_graph(self):
        time_data = self.main_window.time_history
        if not time_data:
            QMessageBox.warning(
                self, "אין נתונים", "יש להריץ סימולציה לפני שרטוט הגרף."
            )
            return
        if self.body_combo.currentIndex() == 0:
            temp_data = self.main_window.body1_temp_history
            label = "Body 1"
        else:
            temp_data = self.main_window.body2_temp_history
            label = "Body 2"
        self.ax.plot(time_data, temp_data, linewidth=2, label=label)
        self.ax.legend()
        self.canvas.draw()
    def clear_graph(self):
        self.setup_graph()
    def export_to_csv(self):
        time_data = self.main_window.time_history
        body1_data = self.main_window.body1_temp_history
        body2_data = self.main_window.body2_temp_history
        if not time_data:
            QMessageBox.warning(
                self, "אין נתונים", "יש להריץ סימולציה לפני ייצוא הנתונים."
            )
            return

        file_path = os.path.abspath("heat_transfer_data.csv")
        try:
            with open(file_path, "w", newline="", encoding="utf-8-sig") as f:
                writer = csv.writer(f)
                writer.writerow(
                    ["Time [s]", "Temperature 1 [°C]", "Temperature 2 [°C]"]
                )
                for t, t1, t2 in zip(time_data, body1_data, body2_data):
                    writer.writerow([round(t, 2), round(t1, 2), round(t2, 2)])
            os.startfile(file_path)
        except PermissionError:
            QMessageBox.warning(
                self,
                "קובץ פתוח",
                "לא ניתן לשמור את הקובץ כי הוא פתוח כרגע באקסל.\n"
                "סגור את הקובץ באקסל ונסה שוב.",
            )