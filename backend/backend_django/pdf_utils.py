from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, PageBreak, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER
from reportlab.pdfgen import canvas
from io import BytesIO
from datetime import datetime

CHEMFLOW_CYAN = colors.HexColor('#00f0ff')
CHEMFLOW_ORANGE = colors.HexColor('#ff6600')
CHEMFLOW_BLUE = colors.HexColor('#0066ff')
CHEMFLOW_DARK = colors.HexColor('#0a0e1a')
CHEMFLOW_CARD = colors.HexColor('#141e2e')
CHEMFLOW_GRAY = colors.HexColor('#8fa5c7')

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        canvas.Canvas.__init__(self, *args, **kwargs)
        self.pages = []
        
    def showPage(self):
        self.pages.append(dict(self.__dict__))
        self._startPage()
        
    def save(self):
        page_count = len(self.pages)
        for page_num, page in enumerate(self.pages, 1):
            self.__dict__.update(page)
            self.draw_page_number(page_num, page_count)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)
        
    def draw_page_number(self, page_num, page_count):
        self.setStrokeColor(CHEMFLOW_CYAN)
        self.setLineWidth(2)
        self.line(0.75*inch, 0.75*inch, A4[0] - 0.75*inch, 0.75*inch)

        self.setFont('Helvetica', 9)
        self.setFillColor(CHEMFLOW_GRAY)
        page_text = f"Page {page_num} of {page_count}"
        self.drawRightString(A4[0] - 0.75*inch, 0.5*inch, page_text)
        
        self.setFillColor(CHEMFLOW_CYAN)
        self.setFont('Helvetica-Bold', 10)
        self.drawString(0.75*inch, 0.5*inch, "ChemFlow Analysis Platform")


def generate_summary_pdf(analysis):
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer, 
        pagesize=A4,
        leftMargin=0.75*inch,
        rightMargin=0.75*inch,
        topMargin=1*inch,
        bottomMargin=1*inch
    )
    
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'ChemFlowTitle',
        parent=styles['Title'],
        fontSize=28,
        textColor=CHEMFLOW_CYAN,
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    

    subtitle_style = ParagraphStyle(
        'ChemFlowSubtitle',
        parent=styles['Normal'],
        fontSize=14,
        textColor=CHEMFLOW_GRAY,
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica'
    )
    
   
    section_style = ParagraphStyle(
        'ChemFlowSection',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=CHEMFLOW_ORANGE,
        spaceBefore=20,
        spaceAfter=12,
        fontName='Helvetica-Bold',
        borderWidth=2,
        borderColor=CHEMFLOW_CYAN,
        borderPadding=8,
        backColor=colors.HexColor('#141e2e')
    )
    
    param_style = ParagraphStyle(
        'ChemFlowParam',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=CHEMFLOW_CYAN,
        spaceBefore=15,
        spaceAfter=8,
        fontName='Helvetica-Bold'
    )
    
    info_style = ParagraphStyle(
        'ChemFlowInfo',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#e8f0ff'),
        fontName='Helvetica'
    )
    
    elements = []
    
    elements.append(Spacer(1, 1.5*inch))
    

    elements.append(Paragraph("CHEMFLOW", title_style))
    elements.append(Paragraph("Equipment Analysis Report", subtitle_style))
    
    elements.append(Spacer(1, 0.5*inch))
    
    report_info = [
        ["Report Generated:", datetime.now().strftime("%B %d, %Y at %H:%M")],
        ["Upload Date:", str(analysis.csv_file.uploaded_at)],
        ["Total Records:", str(analysis.row_count)],
        ["Analysis ID:", str(analysis.id)]
    ]
    
    info_table = Table(report_info, colWidths=[2.5*inch, 3.5*inch])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), CHEMFLOW_CARD),
        ('TEXTCOLOR', (0, 0), (0, -1), CHEMFLOW_CYAN),
        ('TEXTCOLOR', (1, 0), (1, -1), colors.HexColor('#e8f0ff')),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 12),
        ('RIGHTPADDING', (0, 0), (-1, -1), 12),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 1, CHEMFLOW_CYAN),
    ]))
    
    elements.append(info_table)
    elements.append(PageBreak())
    
    elements.append(Paragraph("Executive Summary", section_style))
    elements.append(Spacer(1, 12))
    
    summary_text = f"""
    This report presents a comprehensive statistical analysis of chemical equipment data 
    containing <b>{analysis.row_count}</b> records across multiple parameters. The analysis 
    includes measures of central tendency, dispersion, and distribution characteristics 
    for each equipment parameter.
    """
    elements.append(Paragraph(summary_text, info_style))
    elements.append(Spacer(1, 20))
    
    elements.append(Paragraph("Statistical Analysis by Parameter", section_style))
    elements.append(Spacer(1, 12))
    
    for idx, (column, stats) in enumerate(analysis.stats.items()):
        elements.append(Paragraph(f"Parameter: {column.upper()}", param_style))
        
      
        table_data = [
            ["Metric", "Value", "Description"]
        ]
        
        metric_info = {
            'mean': 'Average value',
            'median': 'Middle value',
            'mode': 'Most frequent value',
            'std': 'Standard deviation',
            'min': 'Minimum value',
            'max': 'Maximum value',
            'q1': 'First quartile (25th percentile)',
            'q3': 'Third quartile (75th percentile)',
            'iqr': 'Interquartile range',
            'p05': '5th percentile',
            'p95': '95th percentile',
            'outlier_count': 'Number of outliers detected'
        }
        
        for metric_name, value in stats.items():
            formatted_value = f"{value:.4f}" if isinstance(value, float) else str(value)
            description = metric_info.get(metric_name, '')
            table_data.append([metric_name.upper(), formatted_value, description])
        
        col_widths = [1.5*inch, 1.5*inch, 3.5*inch]
        table = Table(table_data, colWidths=col_widths, repeatRows=1)
        
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), CHEMFLOW_CYAN),
            ('TEXTCOLOR', (0, 0), (-1, 0), CHEMFLOW_DARK),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
            
            ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#1a2332')),
            ('TEXTCOLOR', (0, 1), (0, -1), CHEMFLOW_ORANGE),
            ('TEXTCOLOR', (1, 1), (-1, -1), colors.HexColor('#e8f0ff')),
            ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
            ('FONTNAME', (1, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('ALIGN', (0, 1), (0, -1), 'LEFT'),
            ('ALIGN', (1, 1), (1, -1), 'RIGHT'),
            ('ALIGN', (2, 1), (2, -1), 'LEFT'),
            
            ('GRID', (0, 0), (-1, -1), 1, CHEMFLOW_GRAY),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            
            *[('BACKGROUND', (0, i), (-1, i), colors.HexColor('#0f1628')) 
              for i in range(2, len(table_data), 2)]
        ]))
        
        elements.append(table)
        elements.append(Spacer(1, 20))
        
        if (idx + 1) % 2 == 0 and (idx + 1) < len(analysis.stats):
            elements.append(PageBreak())
    
    elements.append(Spacer(1, 30))
    footer_note = """
    <i>Note: This report was automatically generated by the ChemFlow Analysis Platform. 
    Statistical outliers are identified using the IQR method (values beyond 1.5 × IQR from Q1/Q3). 
    For questions or support, please contact your system administrator.</i>
    """
    footer_style = ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=9,
        textColor=CHEMFLOW_GRAY,
        fontName='Helvetica-Oblique',
        alignment=TA_CENTER
    )
    elements.append(Paragraph(footer_note, footer_style))
    
    doc.build(elements, canvasmaker=NumberedCanvas)
    
    buffer.seek(0)
    return buffer