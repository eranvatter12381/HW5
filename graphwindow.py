from PySide6.QtWidgets import QVBoxLayout, QWidget
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.backends.backend_qtagg import NavigationToolbar2QT as NavigationToolbar
from matplotlib.figure import Figure


class GraphWindow(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window  
        self.setWindowTitle("גרף טמפרטורות לאורך זמן")
        self.resize(700, 500)
        layout = QVBoxLayout()
        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        self.toolbar = NavigationToolbar(self.canvas, self)
        layout.addWidget(self.toolbar)
        layout.addWidget(self.canvas)
        self.setLayout(layout)
        self.setup_empty_graph()
    def setup_empty_graph(self):
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.set_title("Temperature vs. Time")
        ax.set_xlabel("Time (s)")
        ax.set_ylabel("Temperature (°C)")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        self.canvas.draw()