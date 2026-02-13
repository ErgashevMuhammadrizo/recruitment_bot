from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime
import os


class PDFGenerator:
    """Generate PDF reports for candidates"""
    
    @staticmethod
    def create_candidate_report(candidates: list, category_name: str, output_path: str) -> str:
        """Create PDF report for filtered candidates"""
        
        # Create PDF document
        doc = SimpleDocTemplate(
            output_path,
            pagesize=A4,
            rightMargin=0.75*inch,
            leftMargin=0.75*inch,
            topMargin=0.75*inch,
            bottomMargin=0.75*inch
        )
        
        # Container for PDF elements
        story = []
        
        # Styles
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1a1a1a'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        )
        
        normal_style = ParagraphStyle(
            'CustomNormal',
            parent=styles['Normal'],
            fontSize=10,
            textColor=colors.HexColor('#34495e'),
            spaceAfter=6,
            fontName='Helvetica'
        )
        
        # Title
        title = Paragraph(f"NOMZODLAR RO'YXATI", title_style)
        story.append(title)
        story.append(Spacer(1, 0.2*inch))
        
        # Header information
        header_info = [
            [Paragraph("<b>Kategoriya:</b>", normal_style), Paragraph(category_name, normal_style)],
            [Paragraph("<b>Jami nomzodlar:</b>", normal_style), Paragraph(str(len(candidates)), normal_style)],
            [Paragraph("<b>Sana:</b>", normal_style), Paragraph(datetime.now().strftime('%d.%m.%Y %H:%M'), normal_style)],
        ]
        
        header_table = Table(header_info, colWidths=[2*inch, 4*inch])
        header_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#ecf0f1')),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#2c3e50')),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#bdc3c7'))
        ]))
        
        story.append(header_table)
        story.append(Spacer(1, 0.3*inch))
        
        # Candidates
        for idx, candidate in enumerate(candidates, 1):
            # Candidate header
            candidate_name = f"{idx}. {candidate['first_name']} {candidate['last_name']}"
            story.append(Paragraph(candidate_name, heading_style))
            
            # Basic info
            basic_info = []
            basic_info.append([
                Paragraph("<b>Telefon:</b>", normal_style),
                Paragraph(candidate.get('phone', 'N/A'), normal_style)
            ])
            basic_info.append([
                Paragraph("<b>Ball:</b>", normal_style),
                Paragraph(f"{candidate.get('total_score', 0)} ball", normal_style)
            ])
            
            basic_table = Table(basic_info, colWidths=[1.5*inch, 4.5*inch])
            basic_table.setStyle(TableStyle([
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 9),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
                ('TOPPADDING', (0, 0), (-1, -1), 4),
            ]))
            
            story.append(basic_table)
            story.append(Spacer(1, 0.1*inch))
            
            # Answers
            if candidate.get('answers'):
                story.append(Paragraph("<b>Javoblar:</b>", normal_style))
                story.append(Spacer(1, 0.05*inch))
                
                answers_data = []
                for answer in candidate['answers']:
                    # Clean question text
                    question_text = answer['question_text']
                    for emoji in ['👤 ', '📱 ', '💼 ', '🚗 ', '💻 ', '⏰ ', '📍 ', '🎓 ', '🌐 ']:
                        question_text = question_text.replace(emoji, '')
                    
                    answers_data.append([
                        Paragraph(question_text, normal_style),
                        Paragraph(str(answer['answer']), normal_style)
                    ])
                
                answers_table = Table(answers_data, colWidths=[3*inch, 3*inch])
                answers_table.setStyle(TableStyle([
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                    ('FONTSIZE', (0, 0), (-1, -1), 9),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                    ('TOPPADDING', (0, 0), (-1, -1), 6),
                    ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#ecf0f1')),
                    ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f8f9fa')),
                ]))
                
                story.append(answers_table)
            
            # Separator
            story.append(Spacer(1, 0.15*inch))
            story.append(Paragraph("_" * 80, normal_style))
            story.append(Spacer(1, 0.2*inch))
            
            # Page break every 3 candidates
            if idx % 3 == 0 and idx < len(candidates):
                story.append(PageBreak())
        
        # Build PDF
        doc.build(story)
        
        return output_path
    
    @staticmethod
    async def generate_report(candidates: list, category_name: str) -> str:
        """Generate PDF report and return file path"""
        # Create output directory if not exists
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        output_dir = os.path.join(BASE_DIR, "exports")
        os.makedirs(output_dir, exist_ok=True)
        
        # Generate filename
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"candidates_{category_name}_{timestamp}.pdf"
        output_path = os.path.join(output_dir, filename)
        
        # Generate PDF
        PDFGenerator.create_candidate_report(candidates, category_name, output_path)
        
        return output_path
