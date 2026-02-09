from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QGraphicsDropShadowEffect, QScrollArea)
from PyQt5.QtCore import Qt, QPropertyAnimation, QEasingCurve, QTimer
from PyQt5.QtGui import QFont, QPalette, QColor, QPainter, QLinearGradient, QPixmap

class LandingPage(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.setup_ui()
        
    def setup_ui(self):
        outer_layout = QVBoxLayout()
        outer_layout.setContentsMargins(0, 0, 0, 0)
        outer_layout.setSpacing(0)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)

        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        header = self.create_header()
        content_layout.addWidget(header)
        
        hero = self.create_hero_section()
        content_layout.addWidget(hero, 1)
        
        features = self.create_features_section()
        content_layout.addWidget(features)
        
        footer = self.create_footer()
        content_layout.addWidget(footer)
        
        scroll.setWidget(content)
        self.setLayout(outer_layout)
        outer_layout.addWidget(scroll)

        self.apply_styles()
        
    def create_header(self):
        header = QFrame()
        header.setFixedHeight(80)
        header.setObjectName("header")
        
        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(40, 0, 40, 0)
        
        # Logo
        logo = QLabel("CHEMFLOW")
        logo.setObjectName("logo")
        logo.setFont(QFont("Bahnschrift", 24, QFont.Black))
        
        header_layout.addWidget(logo)
        header_layout.addStretch()
        
        # Login button
        login_btn = QPushButton("LOGIN")
        login_btn.setObjectName("headerLoginBtn")
        login_btn.setFont(QFont("Calibri", 12, QFont.DemiBold))
        login_btn.setFixedSize(140, 45)
        login_btn.setCursor(Qt.PointingHandCursor)
        login_btn.clicked.connect(
            lambda: self.main_window.stack.setCurrentIndex(1)
        )
        
        glow = QGraphicsDropShadowEffect()
        glow.setBlurRadius(20)
        glow.setColor(QColor(0, 240, 255, 100))
        glow.setOffset(0, 0)
        login_btn.setGraphicsEffect(glow)
        
        header_layout.addWidget(login_btn)
        header.setLayout(header_layout)
        
        return header
        
    def create_hero_section(self):
        hero = QFrame()
        hero.setObjectName("hero")
        
        hero_layout = QVBoxLayout()
        hero_layout.setAlignment(Qt.AlignCenter)
        hero_layout.setSpacing(30)
        
        title = QLabel("CHEMFLOW")
        title.setObjectName("heroTitle")
        title.setFont(QFont("Bahnschrift", 72, QFont.Black))
        title.setAlignment(Qt.AlignCenter)
        
        title_glow = QGraphicsDropShadowEffect()
        title_glow.setBlurRadius(30)
        title_glow.setColor(QColor(0, 240, 255, 150))
        title_glow.setOffset(0, 0)
        title.setGraphicsEffect(title_glow)
        
        subtitle = QLabel("Advanced Chemical Equipment Analysis Platform")
        subtitle.setObjectName("heroSubtitle")
        subtitle.setFont(QFont("Calibri", 20, QFont.Normal))
        subtitle.setAlignment(Qt.AlignCenter)
        
        description = QLabel(
            "Harness the power of intelligent data analysis for your chemical\n"
            "processing equipment. Upload, analyze, and optimize your equipment\n"
            "performance with cutting-edge analytics and real-time insights."
        )
        description.setObjectName("heroDescription")
        description.setFont(QFont("Calibri", 14, QFont.Normal))
        description.setAlignment(Qt.AlignCenter)
        description.setWordWrap(True)
        
        cta_btn = QPushButton("GET STARTED")
        cta_btn.setObjectName("ctaBtn")
        cta_btn.setFont(QFont("Calibri", 14, QFont.Bold))
        cta_btn.setFixedSize(250, 60)
        cta_btn.setCursor(Qt.PointingHandCursor)
        cta_btn.clicked.connect(
            lambda: self.main_window.stack.setCurrentIndex(1)
        )
        
        cta_glow = QGraphicsDropShadowEffect()
        cta_glow.setBlurRadius(25)
        cta_glow.setColor(QColor(255, 102, 0, 120))
        cta_glow.setOffset(0, 5)
        cta_btn.setGraphicsEffect(cta_glow)
        
        hero_layout.addStretch()
        hero_layout.addWidget(title)
        hero_layout.addWidget(subtitle)
        hero_layout.addSpacing(20)
        hero_layout.addWidget(description)
        hero_layout.addSpacing(30)
        hero_layout.addWidget(cta_btn, alignment=Qt.AlignCenter)
        hero_layout.addStretch()
        
        hero.setLayout(hero_layout)
        return hero
        
    def create_features_section(self):
        features_container = QFrame()
        features_container.setObjectName("featuresContainer")
        
        features_layout = QVBoxLayout()
        features_layout.setContentsMargins(60, 40, 60, 40)
        
        section_title = QLabel("CORE CAPABILITIES")
        section_title.setObjectName("sectionTitle")
        section_title.setFont(QFont("Bahnschrift", 28, QFont.Bold))
        section_title.setAlignment(Qt.AlignCenter)
        features_layout.addWidget(section_title)
        features_layout.addSpacing(30)

        features_row = QHBoxLayout()
        features_row.setSpacing(30)

        feature1 = self.create_feature_card(
            "icons/data_table.svg",
            "DATA UPLOAD",
            "Seamlessly upload CSV files with\nequipment data for instant processing"
        )
        
        feature2 = self.create_feature_card(
            "icons/settings.svg",
            "REAL-TIME ANALYSIS",
            "Advanced algorithms identify trends\nand optimization opportunities"
        )
        
        feature3 = self.create_feature_card(
            "icons/data_exploration.svg",
            "STATISTICAL INSIGHTS",
            "Generate comprehensive reports and\nactionable insights for your operations"
        )
        
        features_row.addWidget(feature1)
        features_row.addWidget(feature2)
        features_row.addWidget(feature3)
        
        features_layout.addLayout(features_row)
        features_container.setLayout(features_layout)
        
        return features_container
        
    def create_feature_card(self, icon, title, description):
        card = QFrame()
        card.setObjectName("featureCard")
        
        card_layout = QVBoxLayout()
        card_layout.setAlignment(Qt.AlignCenter)
        card_layout.setSpacing(15)
        
        icon_label = QLabel()
        pixmap = QPixmap(icon)
        icon_label.setPixmap(pixmap.scaled(36,36, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        icon_label.setObjectName("featureIcon")
        icon_label.setFont(QFont("Segoe UI Emoji", 36))
        icon_label.setAlignment(Qt.AlignCenter)
        
        title_label = QLabel(title)
        title_label.setObjectName("featureTitle")
        title_label.setFont(QFont("Bahnschrift", 13, QFont.Bold))
        title_label.setAlignment(Qt.AlignCenter)
        
        desc_label = QLabel(description)
        desc_label.setObjectName("featureDescription")
        desc_label.setFont(QFont("Calibri", 11, QFont.Normal))
        desc_label.setAlignment(Qt.AlignCenter)
        desc_label.setWordWrap(True)
        
        card_layout.addWidget(icon_label)
        card_layout.addWidget(title_label)
        card_layout.addWidget(desc_label)
        
        card.setLayout(card_layout)

        card_glow = QGraphicsDropShadowEffect()
        card_glow.setBlurRadius(15)
        card_glow.setColor(QColor(0, 240, 255, 50))
        card_glow.setOffset(0, 0)
        card.setGraphicsEffect(card_glow)
        
        return card
        
    def create_footer(self):
        footer = QFrame()
        footer.setObjectName("footer")
        footer.setFixedHeight(60)
        
        footer_layout = QVBoxLayout()
        footer_layout.setAlignment(Qt.AlignCenter)
        
        footer_text = QLabel("© 2026 ChemFlow. Advanced Chemical Equipment Analysis Platform.")
        footer_text.setObjectName("footerText")
        footer_text.setFont(QFont("Calibri", 10, QFont.Normal))
        footer_text.setAlignment(Qt.AlignCenter)
        
        footer_layout.addWidget(footer_text)
        footer.setLayout(footer_layout)
        
        return footer
        
    def apply_styles(self):
        self.setStyleSheet("""
            #header {
                background-color: #0f1628;
                border-bottom: 2px solid #00f0ff;
            }
            
            #logo {
                color: #00f0ff;
                letter-spacing: 3px;
            }
            
            #headerLoginBtn {
                background: transparent;
                color: #00f0ff;
                border: 2px solid #00f0ff;
                border-radius: 0px;
                letter-spacing: 2px;
                padding: 10px 20px;
            }
            
            #headerLoginBtn:hover {
                background: #00f0ff;
                color: #0a0e1a;
            }
            
            #headerLoginBtn:pressed {
                background: #00b8cc;
            }
            
            #hero {
                background-color: #0f1628;
            }
            
            #heroTitle {
                color: #00f0ff;
                letter-spacing: 8px;
            }
            
            #heroSubtitle {
                color: #8fa5c7;
                letter-spacing: 2px;
            }
            
            #heroDescription {
                color: #8fa5c7;
                line-height: 1.6;
            }
            
            /* CTA Button */
            #ctaBtn {
                background: #ff6600;
                color: white;
                border: none;
                border-radius: 0px;
                letter-spacing: 3px;
                padding: 15px 30px;
            }
            
            #ctaBtn:hover {
                background: #ff8833;
            }
            
            #ctaBtn:pressed {
                background: #cc5200;
            }
            
            /* Features Container */
            #featuresContainer {
                background: #141e2e;
                border-top: 2px solid #00f0ff;
                border-bottom: 2px solid #00f0ff;
            }
            
            /* Section Title */
            #sectionTitle {
                color: #e8f0ff;
                letter-spacing: 4px;
            }
            
            #featureCard {
                background: #1a2332;
                border: 1px solid #00f0ff;
                border-radius: 0px;
                padding: 20px;
                height: 500px;           
                           
            }
            
            #featureCard:hover {
                background: #1f2a3d;
                border: 2px solid #ff6600;
            }
            
            #featureIcon {
                color: #00f0ff;
            }
            
            #featureTitle {
                color: #00f0ff;
                letter-spacing: 2px;
            }
            
            #featureDescription {
                color: #8fa5c7;
                line-height: 1.5;
            }
            
            /* Footer */
            #footer {
                background: transparent;
                border-top: 1px solid #1a2332;
            }
            
            #footerText {
                color: #8fa5c7;
            }
        """)
        