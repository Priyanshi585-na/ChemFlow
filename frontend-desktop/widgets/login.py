from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QLineEdit, QFrame,
                             QGraphicsDropShadowEffect, QMessageBox)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QColor

class LoginPage(QWidget):
    login_successful = pyqtSignal()
    
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.setup_ui()
        
    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        back_btn_container = QFrame()
        back_btn_layout = QHBoxLayout()
        back_btn_layout.setContentsMargins(30, 30, 0, 0)
        
        back_btn = QPushButton("← BACK TO HOME")
        back_btn.setObjectName("backBtn")
        back_btn.setFont(QFont("Calibri", 11, QFont.DemiBold))
        back_btn.setFixedSize(160, 40)
        back_btn.setCursor(Qt.PointingHandCursor)
        back_btn.clicked.connect(
            lambda: self.main_window.stack.setCurrentIndex(0)
        )
        
        back_btn_layout.addWidget(back_btn)
        back_btn_layout.addStretch()
        back_btn_container.setLayout(back_btn_layout)
        
        main_layout.addWidget(back_btn_container)
        
        center_layout = QHBoxLayout()
        center_layout.addStretch()
        
        login_card = self.create_login_card()
        center_layout.addWidget(login_card)
        center_layout.addStretch()
        
        main_layout.addStretch()
        main_layout.addLayout(center_layout)
        main_layout.addStretch()
        
        self.setLayout(main_layout)
        self.apply_styles()
        
    def create_login_card(self):
        card = QFrame()
        card.setObjectName("loginCard")
        card.setFixedSize(500, 650)
        
        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(50, 40, 50, 40)
        card_layout.setSpacing(0)

        logo = QLabel("CHEMFLOW")
        logo.setObjectName("loginLogo")
        logo.setFont(QFont("Bahnschrift", 32, QFont.Black))
        logo.setAlignment(Qt.AlignCenter)
        
        logo_glow = QGraphicsDropShadowEffect()
        logo_glow.setBlurRadius(25)
        logo_glow.setColor(QColor(0, 240, 255, 150))
        logo_glow.setOffset(0, 0)
        logo.setGraphicsEffect(logo_glow)
        
        card_layout.addWidget(logo)
        
        subtitle = QLabel("ANALYSIS PLATFORM")
        subtitle.setObjectName("loginSubtitle")
        subtitle.setFont(QFont("Calibri", 11, QFont.Medium))
        subtitle.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(subtitle)
        
        card_layout.addSpacing(40)
        
        welcome = QLabel("WELCOME BACK")
        welcome.setObjectName("welcomeTitle")
        welcome.setFont(QFont("Bahnschrift", 20, QFont.Bold))
        welcome.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(welcome)
        
        welcome_desc = QLabel("Access your equipment analysis dashboard")
        welcome_desc.setObjectName("welcomeDesc")
        welcome_desc.setFont(QFont("Calibri", 12, QFont.Normal))
        welcome_desc.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(welcome_desc)
        
        card_layout.addSpacing(40)
        
        username_label = QLabel("username")
        username_label.setObjectName("fieldLabel")
        username_label.setFont(QFont("Calibri", 10, QFont.DemiBold))
        card_layout.addWidget(username_label)
        
        self.username_input = QLineEdit()
        self.username_input.setObjectName("inputField")
        self.username_input.setPlaceholderText("engineer@chemflow.com")
        self.username_input.setFont(QFont("Calibri", 12, QFont.Medium))
        self.username_input.setFixedHeight(50)
        card_layout.addWidget(self.username_input)
        
        card_layout.addSpacing(20)
        
        password_label = QLabel("password")
        password_label.setObjectName("fieldLabel")
        password_label.setFont(QFont("Calibri", 10, QFont.DemiBold))
        card_layout.addWidget(password_label)
        
        self.password_input = QLineEdit()
        self.password_input.setObjectName("inputField")
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setFont(QFont("Calibri", 12, QFont.Medium))
        self.password_input.setFixedHeight(50)
        self.password_input.setEchoMode(QLineEdit.Password)
        card_layout.addWidget(self.password_input)
        
        card_layout.addSpacing(30)
        
        login_btn = QPushButton("LOGIN")
        login_btn.setObjectName("loginBtn")
        login_btn.setFont(QFont("Calibri", 13, QFont.Bold))
        login_btn.setFixedHeight(55)
        login_btn.setCursor(Qt.PointingHandCursor)
        login_btn.clicked.connect(self.handle_login)
        
        login_glow = QGraphicsDropShadowEffect()
        login_glow.setBlurRadius(20)
        login_glow.setColor(QColor(255, 102, 0, 120))
        login_glow.setOffset(0, 5)
        login_btn.setGraphicsEffect(login_glow)
        
        card_layout.addWidget(login_btn)
        
        card_layout.addSpacing(25)
        card.setLayout(card_layout)
    
        card_glow = QGraphicsDropShadowEffect()
        card_glow.setBlurRadius(40)
        card_glow.setColor(QColor(0, 240, 255, 80))
        card_glow.setOffset(0, 10)
        card.setGraphicsEffect(card_glow)
        
        return card
        
    def handle_login(self):
        username = self.username_input.text()
        password = self.password_input.text()

        if not username or not password:
            QMessageBox.warning(self, "Error", " Please enter the credentials")
        
        try:
            success = self.main_window.api.login(username, password)

            if success:
                QMessageBox.information(self, "Success","Login Successful")
                self.main_window.stack.setCurrentIndex(2)

            else:
                QMessageBox.critical(self, "Failed","Invalid Credentials")
            
        except Exception as e:
            QMessageBox.critical(self, "Error","Internal Server Error")
       
    
        
    def apply_styles(self):
        self.setStyleSheet("""
            #backBtn {
                background-color: rgba(20, 30, 50, 0.6);
                color: #00f0ff;
                border: 1px solid rgba(0, 240, 255, 0.3);
                border-radius: 0px;
                letter-spacing: 2px;
                padding: 8px 15px;
            }
            
            #backBtn:hover {
                background: rgba(20, 30, 50, 0.9);
                border-color: #00f0ff;
            }
            
            #loginCard {
                background-color: #0f1628;
                border: 1px solid rgba(0, 240, 255, 0.3);
                border-radius: 0px;
            }
            
            #loginLogo {
                color: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 #00f0ff,
                    stop:1 #0066ff
                );
                letter-spacing: 5px;
            }
            
            #loginSubtitle {
                color: #8fa5c7;
                letter-spacing: 3px;
                margin-top: 5px;
            }
            
            #welcomeTitle {
                color: #e8f0ff;
                letter-spacing: 3px;
            }
            
            #welcomeDesc {
                color: #8fa5c7;
                margin-top: 8px;
            }
            
            #fieldLabel {
                color: #00f0ff;
                letter-spacing: 2px;
                margin-bottom: 8px;
            }
            
            #inputField {
                background-color: rgba(20, 30, 50, 0.8);
                border: 1px solid rgba(0, 240, 255, 0.2);
                border-radius: 0px;
                color: #e8f0ff;
                padding: 0 15px;
            }
            
            #inputField:focus {
                border: 1px solid #00f0ff;
                background: rgba(20, 30, 50, 0.95);
            }
            
            #inputField::placeholder {
                color: rgba(143, 165, 199, 0.5);
            }
            
          
            #loginBtn {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 #ff6600,
                    stop:1 #ff3300
                );
                color: white;
                border: none;
                border-radius: 0px;
                letter-spacing: 3px;
            }
            
            #loginBtn:hover {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 #ff8833,
                    stop:1 #ff5533
                );
            }
            
            #loginBtn:pressed {
                background: #cc5200;
            }
            
        """)