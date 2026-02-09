import sys
from PyQt5.QtWidgets import QApplication, QLabel, QWidget
from ui.main_window import MainWindow

app = QApplication(sys.argv)
window = MainWindow()
window.setGeometry(0,0,500,500)
window.setWindowTitle("ChemFlow")

window.show()
sys.exit(app.exec_())