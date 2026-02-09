import sys
from PyQt5.QtWidgets import QMainWindow,QApplication,QStackedWidget
from widgets.dashboard import DashboardPage
from widgets.landing import LandingPage
from widgets.login import LoginPage
from services.handle_login import LoginApiClient


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("ChemFlow")
        self.setGeometry(200,200,800,500)
        self.api = LoginApiClient()

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.landing_page = LandingPage(self)
        self.dashbaord_page = DashboardPage(self, self.api._headers)
        self.login_page = LoginPage(self)

        self.stack.addWidget(self.landing_page)
        self.stack.addWidget(self.login_page)
        self.stack.addWidget(self.dashbaord_page)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


       