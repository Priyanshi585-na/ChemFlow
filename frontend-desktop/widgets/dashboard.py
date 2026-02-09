from PyQt5.QtWidgets import (QWidget, QPushButton, QComboBox, QVBoxLayout, 
                             QHBoxLayout, QFileDialog, QLabel, QFrame,
                             QGraphicsDropShadowEffect, QScrollArea, QSizePolicy)
from PyQt5.QtCore import Qt, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QFont, QColor
from services.csv_loader import csv_loader
from services.history_reader import history_reader
from services.dowload_summary import download_summary
from widgets.charts import BarChart, LineChart

class DashboardPage(QWidget):
    def __init__(self, main_window, headers):
        super().__init__()
        self.main_window = main_window
        self.setup_ui()
        self.apply_styles()
        
    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        header = self.create_header()
        main_layout.addWidget(header)
        
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.NoFrame)
        scroll_area.setObjectName("scrollArea")
        
        content_widget = QWidget()
        self.main_layout = QVBoxLayout()
        self.main_layout.setContentsMargins(30, 30, 30, 30)
        self.main_layout.setSpacing(25)
        
        upload_card = self.create_upload_section()
        self.main_layout.addWidget(upload_card)
        
        bar_chart_card = self.create_bar_chart_section()
        self.main_layout.addWidget(bar_chart_card)
        
        line_chart_card = self.create_line_chart_section()
        self.main_layout.addWidget(line_chart_card)
        
        download_section = self.create_download_section()
        self.main_layout.addWidget(download_section)
        
        self.main_layout.addStretch()
        
        content_widget.setLayout(self.main_layout)
        scroll_area.setWidget(content_widget)
        
        main_layout.addWidget(scroll_area)
        self.setLayout(main_layout)
        
        self.show_bar_chart()
        self.show_line_chart()
        
    def create_header(self):
        header = QFrame()
        header.setObjectName("dashboardHeader")
        header.setFixedHeight(80)
        
        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(40, 0, 40, 0)
        
        left_layout = QVBoxLayout()
        left_layout.setSpacing(5)
        
        title = QLabel("CHEMFLOW DASHBOARD")
        title.setObjectName("dashboardTitle")
        title.setFont(QFont("Bahnschrift", 22, QFont.Black))
        
        subtitle = QLabel("Equipment Analysis & Performance Monitoring")
        subtitle.setObjectName("dashboardSubtitle")
        subtitle.setFont(QFont("Calibri", 11, QFont.Medium))
        
        left_layout.addWidget(title)
        left_layout.addWidget(subtitle)
        
        header_layout.addLayout(left_layout)
        header_layout.addStretch()
        
        status_container = QFrame()
        status_container.setObjectName("statusContainer")
        status_container.setFixedSize(180, 45)
        
        status_layout = QHBoxLayout()
        status_layout.setContentsMargins(15, 0, 15, 0)
        status_layout.setSpacing(10)
        
        status_dot = QLabel("●")
        status_dot.setObjectName("statusDot")
        status_dot.setFont(QFont("Arial", 12))
        
        status_text = QLabel("SYSTEM ACTIVE")
        status_text.setObjectName("statusText")
        status_text.setFont(QFont("Calibri", 10, QFont.Bold))
        
        status_layout.addWidget(status_dot)
        status_layout.addWidget(status_text)
        status_container.setLayout(status_layout)
        
        header_layout.addWidget(status_container)
        header.setLayout(header_layout)
        
        return header
        
    def create_upload_section(self):
        card = QFrame()
        card.setObjectName("dashboardCard")
        
        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(25, 20, 25, 20)
        card_layout.setSpacing(15)
        
        header_layout = QHBoxLayout()
        
        
        title = QLabel("UPLOAD DATASET")
        title.setObjectName("cardTitle")
        title.setFont(QFont("Bahnschrift", 14, QFont.Bold))
        
        header_layout.addWidget(title)
        header_layout.addStretch()
        
        card_layout.addLayout(header_layout)
        
        self.upload_btn = QPushButton("UPLOAD CSV FILE")
        self.upload_btn.setObjectName("uploadBtn")
        self.upload_btn.setFont(QFont("Calibri", 12, QFont.Bold))
        self.upload_btn.setFixedHeight(50)
        self.upload_btn.setCursor(Qt.PointingHandCursor)
        self.upload_btn.clicked.connect(self.open_csv)
        
        upload_glow = QGraphicsDropShadowEffect()
        upload_glow.setBlurRadius(15)
        upload_glow.setColor(QColor(0, 240, 255, 80))
        upload_glow.setOffset(0, 3)
        self.upload_btn.setGraphicsEffect(upload_glow)
        
        card_layout.addWidget(self.upload_btn)
        
        card.setLayout(card_layout)
        
        card_shadow = QGraphicsDropShadowEffect()
        card_shadow.setBlurRadius(20)
        card_shadow.setColor(QColor(0, 240, 255, 60))
        card_shadow.setOffset(0, 5)
        card.setGraphicsEffect(card_shadow)
        
        return card
        
    def create_bar_chart_section(self):
        card = QFrame()
        card.setObjectName("dashboardCard")
        
        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(25, 20, 25, 20)
        card_layout.setSpacing(20)
        
        header_layout = QHBoxLayout()
        
        title = QLabel("EQUIPMENT TYPE PERFORMANCE")
        title.setObjectName("cardTitle")
        title.setFont(QFont("Bahnschrift", 14, QFont.Bold))
        
        header_layout.addWidget(title)
        header_layout.addStretch()
        
        card_layout.addLayout(header_layout)
        
        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(20)
        
        param_container = QVBoxLayout()
        param_container.setSpacing(8)
        
        param_label = QLabel("PARAMETER")
        param_label.setObjectName("controlLabel")
        param_label.setFont(QFont("Calibri", 10, QFont.DemiBold))
        
        self.param_bar = QComboBox()
        self.param_bar.setObjectName("controlCombo")
        self.param_bar.setFont(QFont("Calibri", 11, QFont.Medium))
        self.param_bar.setFixedHeight(45)
        self.param_bar.addItems(["Temperature", "Pressure", "Flowrate"])
        self.param_bar.currentIndexChanged.connect(self.show_bar_chart)
        
        param_container.addWidget(param_label)
        param_container.addWidget(self.param_bar)
        
        metric_container = QVBoxLayout()
        metric_container.setSpacing(8)
        
        metric_label = QLabel("METRIC")
        metric_label.setObjectName("controlLabel")
        metric_label.setFont(QFont("Calibri", 10, QFont.DemiBold))
        
        self.metric_bar = QComboBox()
        self.metric_bar.setObjectName("controlCombo")
        self.metric_bar.setFont(QFont("Calibri", 11, QFont.Medium))
        self.metric_bar.setFixedHeight(45)
        self.metric_bar.addItems(["mean", "median", "min", "max", "std"])
        self.metric_bar.currentIndexChanged.connect(self.show_bar_chart)
        
        metric_container.addWidget(metric_label)
        metric_container.addWidget(self.metric_bar)
        
        controls_layout.addLayout(param_container, 1)
        controls_layout.addLayout(metric_container, 1)
        
        card_layout.addLayout(controls_layout)
        
        self.bar_container = QFrame()
        self.bar_container.setObjectName("chartContainer")
        self.bar_container.setMinimumHeight(400)
        self.bar_layout = QVBoxLayout()
        self.bar_layout.setContentsMargins(10, 10, 10, 10)
        self.bar_container.setLayout(self.bar_layout)
        
        card_layout.addWidget(self.bar_container)
        card.setLayout(card_layout)
        
        card_shadow = QGraphicsDropShadowEffect()
        card_shadow.setBlurRadius(20)
        card_shadow.setColor(QColor(0, 240, 255, 60))
        card_shadow.setOffset(0, 5)
        card.setGraphicsEffect(card_shadow)
        
        return card
        
    def create_line_chart_section(self):
        card = QFrame()
        card.setObjectName("dashboardCard")
        
        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(25, 20, 25, 20)
        card_layout.setSpacing(20)
        
        header_layout = QHBoxLayout()
        
        title = QLabel("PARAMETER TREND ACROSS UPLOADS")
        title.setObjectName("cardTitle")
        title.setFont(QFont("Bahnschrift", 14, QFont.Bold))
        
        header_layout.addWidget(title)
        header_layout.addStretch()
        
        card_layout.addLayout(header_layout)
        
        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(20)
        
        param_container = QVBoxLayout()
        param_container.setSpacing(8)
        
        param_label = QLabel("PARAMETER")
        param_label.setObjectName("controlLabel")
        param_label.setFont(QFont("Calibri", 10, QFont.DemiBold))
        
        self.param_line = QComboBox()
        self.param_line.setObjectName("controlCombo")
        self.param_line.setFont(QFont("Calibri", 11, QFont.Medium))
        self.param_line.setFixedHeight(45)
        self.param_line.addItems(["Temperature", "Pressure", "Flowrate"])
        self.param_line.currentIndexChanged.connect(self.show_line_chart)
        
        param_container.addWidget(param_label)
        param_container.addWidget(self.param_line)
        
        metric_container = QVBoxLayout()
        metric_container.setSpacing(8)
        
        metric_label = QLabel("METRIC")
        metric_label.setObjectName("controlLabel")
        metric_label.setFont(QFont("Calibri", 10, QFont.DemiBold))
        
        self.metric_line = QComboBox()
        self.metric_line.setObjectName("controlCombo")
        self.metric_line.setFont(QFont("Calibri", 11, QFont.Medium))
        self.metric_line.setFixedHeight(45)
        self.metric_line.addItems([
            "mean", "median", "mode", "std",
            "min", "max", "q1", "q3",
            "iqr", "p05", "p95", "outlier_count"
        ])
        self.metric_line.currentIndexChanged.connect(self.show_line_chart)
        
        metric_container.addWidget(metric_label)
        metric_container.addWidget(self.metric_line)
        
        controls_layout.addLayout(param_container, 1)
        controls_layout.addLayout(metric_container, 1)
        
        card_layout.addLayout(controls_layout)
        
        self.line_container = QFrame()
        self.line_container.setObjectName("chartContainer")
        self.line_container.setMinimumHeight(400)
        self.line_layout = QVBoxLayout()
        self.line_layout.setContentsMargins(10, 10, 10, 10)
        self.line_container.setLayout(self.line_layout)
        
        card_layout.addWidget(self.line_container)
        card.setLayout(card_layout)
        
        card_shadow = QGraphicsDropShadowEffect()
        card_shadow.setBlurRadius(20)
        card_shadow.setColor(QColor(0, 240, 255, 60))
        card_shadow.setOffset(0, 5)
        card.setGraphicsEffect(card_shadow)
        
        return card
        
    def create_download_section(self):
        container = QFrame()
        container.setObjectName("downloadContainer")
        
        layout = QHBoxLayout()
        layout.setContentsMargins(0, 10, 0, 10)
        layout.addStretch()
        
        self.download_btn = QPushButton("DOWNLOAD PDF REPORT")
        self.download_btn.setObjectName("downloadBtn")
        self.download_btn.setFont(QFont("Calibri", 13, QFont.Bold))
        self.download_btn.setFixedSize(350, 55)
        self.download_btn.setCursor(Qt.PointingHandCursor)
        self.download_btn.clicked.connect(self.on_download_clicked)
        
        download_glow = QGraphicsDropShadowEffect()
        download_glow.setBlurRadius(20)
        download_glow.setColor(QColor(255, 102, 0, 120))
        download_glow.setOffset(0, 5)
        self.download_btn.setGraphicsEffect(download_glow)
        
        layout.addWidget(self.download_btn)
        container.setLayout(layout)
        
        return container

    def open_csv(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open CSV", "", "CSV Files (*.csv)"
        )
        if file_path:
            csv_loader(file_path, self.main_window.api)
            self.show_bar_chart()
            self.show_line_chart()

    def show_bar_chart(self):
        response = history_reader(self.main_window.api)
        if not response:
            self.show_empty_state(self.bar_layout, "No data available for bar chart")
            return

        latest = response[0]
        typestats = latest["type_stats"]

        parameter = self.param_bar.currentText()
        metric = self.metric_bar.currentText()

        labels = list(typestats.keys())
        values = [
            round(typestats[t][parameter][metric], 2)
            for t in labels
        ]

        self.clear_bar_chart()
        chart = BarChart(labels, values, f"{parameter} {metric} by type")
        self.bar_layout.addWidget(chart)

    def clear_bar_chart(self):
        while self.bar_layout.count():
            item = self.bar_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

    def show_line_chart(self):
        response = history_reader(self.main_window.api)
        if not response:
            self.show_empty_state(self.line_layout, "No data available for line chart")
            return

        parameter = self.param_line.currentText()
        metric = self.metric_line.currentText()

        labels = [f"Upload {i+1}" for i in range(len(response))]
        values = [
            round(r["stats"][parameter][metric], 2)
            for r in response
        ]

        self.clear_line_chart()
        chart = LineChart(
            labels,
            values,
            f"Overall {parameter} {metric} over time"
        )
        self.line_layout.addWidget(chart)

    def clear_line_chart(self):
        while self.line_layout.count():
            item = self.line_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
                
    def show_empty_state(self, layout, message):
        self.clear_layout(layout)
        
        empty_container = QFrame()
        empty_layout = QVBoxLayout()
        empty_layout.setAlignment(Qt.AlignCenter)
        
        
        text = QLabel(message)
        text.setFont(QFont("Calibri", 13, QFont.Medium))
        text.setAlignment(Qt.AlignCenter)
        text.setObjectName("emptyText")
        
        empty_layout.addWidget(text)
        empty_container.setLayout(empty_layout)
        
        layout.addWidget(empty_container)
        
    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

    def on_download_clicked(self):
        path, _ = QFileDialog.getSaveFileName(
            self, "Save Summary PDF", "ChemFlow_Summary.pdf", "PDF Files(*.pdf)"
        )
        if path:
            download_summary(self.main_window.api,path)
            
    def apply_styles(self):
        self.setStyleSheet("""   
            #scrollArea {
                border: none;
                background: transparent;
            }
            
            QScrollBar:vertical {
                background: rgba(10, 14, 26, 0.5);
                width: 12px;
                border-radius: 6px;
            }
            
            QScrollBar::handle:vertical {
                background: #00f0ff;
                border-radius: 6px;
                min-height: 30px;
            }
            
            QScrollBar::handle:vertical:hover {
                background: #ff6600;
            }
            
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
            
            #dashboardHeader {
                background: rgba(10, 14, 26, 0.9);
                border-bottom: 1px solid rgba(0, 240, 255, 0.3);
            }
            
            #dashboardTitle {
                color: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 #00f0ff,
                    stop:1 #0066ff
                );
                letter-spacing: 3px;
            }
            
            #dashboardSubtitle {
                color: #8fa5c7;
                letter-spacing: 2px;
            }
            
            #statusContainer {
                background: rgba(0, 255, 136, 0.1);
                border: 1px solid rgba(0, 255, 136, 0.3);
            }
            
            #statusDot {
                color: #00ff88;
            }
            
            #statusText {
                color: #00ff88;
                letter-spacing: 1px;
            }
            
            #dashboardCard {
                background: rgba(15, 25, 45, 0.7);
                border: 1px solid rgba(0, 240, 255, 0.3);
                border-radius: 0px;
            }
            
            #dashboardCard:hover {
                border-color: rgba(0, 240, 255, 0.5);
            }
            
            #cardTitle {
                color: #00f0ff;
                letter-spacing: 2px;
            }
            
            #controlLabel {
                color: #00f0ff;
                letter-spacing: 2px;
            }
            
            #controlCombo {
                background: rgba(20, 30, 50, 0.8);
                border: 1px solid rgba(0, 240, 255, 0.2);
                border-radius: 0px;
                color: #e8f0ff;
                padding: 0 15px;
            }
            
            #controlCombo:hover {
                border-color: rgba(0, 240, 255, 0.4);
            }
            
            #controlCombo:focus {
                border: 1px solid #00f0ff;
                background: rgba(20, 30, 50, 0.95);
            }
            
            #controlCombo::drop-down {
                border: none;
                width: 30px;
            }
            
            #controlCombo::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid #00f0ff;
                width: 0;
                height: 0;
            }
            
            QComboBox QAbstractItemView {
                background: rgba(15, 25, 45, 0.95);
                border: 1px solid #00f0ff;
                color: #e8f0ff;
                selection-background-color: rgba(0, 240, 255, 0.3);
                selection-color: #ffffff;
                padding: 5px;
            }
            
            #chartContainer {
                background: rgba(5, 10, 20, 0.3);
                border: 1px solid rgba(0, 240, 255, 0.1);
            }
            
            #uploadBtn {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 rgba(0, 240, 255, 0.2),
                    stop:1 rgba(0, 102, 255, 0.2)
                );
                border: 2px solid #00f0ff;
                color: #00f0ff;
                border-radius: 0px;
                letter-spacing: 2px;
            }
            
            #uploadBtn:hover {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 rgba(0, 240, 255, 0.4),
                    stop:1 rgba(0, 102, 255, 0.4)
                );
                border-color: #00f0ff;
            }
            
            #uploadBtn:pressed {
                background: rgba(0, 240, 255, 0.6);
            }
            
            #downloadContainer {
                background: transparent;
            }
            
            #downloadBtn {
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
            
            #downloadBtn:hover {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 #ff8833,
                    stop:1 #ff5533
                );
            }
            
            #downloadBtn:pressed {
                background: #cc5200;
            }
            
            #emptyIcon {
                color: rgba(143, 165, 199, 0.3);
            }
            
            #emptyText {
                color: #8fa5c7;
            }
        """)