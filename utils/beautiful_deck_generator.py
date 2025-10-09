"""
Beautiful Pitch Deck Generator for Research-to-Startup AI Agent Swarm.
Creates professional, visually appealing pitch decks using reportlab.
Works seamlessly on Streamlit Community Cloud.
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    Frame, PageTemplate, Image
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfgen import canvas
from typing import Dict, List, Any
import io
from datetime import datetime


# Define a modern color palette
class ColorPalette:
    PRIMARY = colors.HexColor('#1E3A8A')  # Deep Blue
    SECONDARY = colors.HexColor('#3B82F6')  # Bright Blue
    ACCENT = colors.HexColor('#10B981')  # Green
    WARNING = colors.HexColor('#F59E0B')  # Orange
    DANGER = colors.HexColor('#EF4444')  # Red
    DARK = colors.HexColor('#1F2937')  # Dark Gray
    LIGHT = colors.HexColor('#F3F4F6')  # Light Gray
    WHITE = colors.white
    TEXT = colors.HexColor('#374151')  # Medium Gray


class NumberedCanvas(canvas.Canvas):
    """Custom canvas for adding page numbers and footer"""
    
    def __init__(self, *args, **kwargs):
        canvas.Canvas.__init__(self, *args, **kwargs)
        self.pages = []
        
    def showPage(self):
        self.pages.append(dict(self.__dict__))
        self._startPage()
        
    def save(self):
        page_count = len(self.pages)
        for page_num, page_dict in enumerate(self.pages, 1):
            self.__dict__.update(page_dict)
            if page_num > 1:  # Skip title page
                self.draw_page_number(page_num - 1, page_count - 1)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)
        
    def draw_page_number(self, page_num, total_pages):
        """Draw page number at bottom of page"""
        page_width = letter[0]
        page_height = letter[1]
        self.setFont('Helvetica', 9)
        self.setFillColor(ColorPalette.TEXT)
        self.drawRightString(
            page_width - 0.5 * inch,
            0.5 * inch,
            f"{page_num} / {total_pages}"
        )


def get_custom_styles():
    """Create custom paragraph styles for the pitch deck"""
    from reportlab.lib.styles import StyleSheet1
    
    # Create a new stylesheet from scratch to avoid conflicts
    styles = StyleSheet1()
    
    # Base style
    styles.add(ParagraphStyle(
        name='Normal',
        fontName='Helvetica',
        fontSize=10,
        leading=12,
        textColor=ColorPalette.TEXT
    ))
    
    # Title slide style
    styles.add(ParagraphStyle(
        name='TitleSlide',
        parent=styles['Normal'],
        fontSize=36,
        textColor=ColorPalette.PRIMARY,
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
        leading=44
    ))
    
    # Subtitle style
    styles.add(ParagraphStyle(
        name='Subtitle',
        parent=styles['Normal'],
        fontSize=18,
        textColor=ColorPalette.SECONDARY,
        spaceAfter=20,
        alignment=TA_CENTER,
        fontName='Helvetica',
        leading=24
    ))
    
    # Slide title style
    styles.add(ParagraphStyle(
        name='SlideTitle',
        parent=styles['Normal'],
        fontSize=24,
        textColor=ColorPalette.PRIMARY,
        spaceAfter=20,
        alignment=TA_LEFT,
        fontName='Helvetica-Bold',
        borderPadding=10,
        borderColor=ColorPalette.SECONDARY,
        borderWidth=0,
        leftIndent=0,
        leading=30
    ))
    
    # Section heading style
    styles.add(ParagraphStyle(
        name='SectionHeading',
        parent=styles['Normal'],
        fontSize=16,
        textColor=ColorPalette.SECONDARY,
        spaceAfter=12,
        spaceBefore=12,
        alignment=TA_LEFT,
        fontName='Helvetica-Bold',
        leading=20
    ))
    
    # Body text style
    styles.add(ParagraphStyle(
        name='BodyText',
        parent=styles['Normal'],
        fontSize=12,
        textColor=ColorPalette.TEXT,
        spaceAfter=10,
        alignment=TA_LEFT,
        fontName='Helvetica',
        leading=16,
        leftIndent=0
    ))
    
    # Bullet point style
    styles.add(ParagraphStyle(
        name='BulletPoint',
        parent=styles['Normal'],
        fontSize=11,
        textColor=ColorPalette.TEXT,
        spaceAfter=8,
        alignment=TA_LEFT,
        fontName='Helvetica',
        leftIndent=20,
        bulletIndent=10,
        leading=15
    ))
    
    # Metric style
    styles.add(ParagraphStyle(
        name='Metric',
        parent=styles['Normal'],
        fontSize=28,
        textColor=ColorPalette.ACCENT,
        spaceAfter=5,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
        leading=34
    ))
    
    # Metric label style
    styles.add(ParagraphStyle(
        name='MetricLabel',
        parent=styles['Normal'],
        fontSize=10,
        textColor=ColorPalette.TEXT,
        spaceAfter=15,
        alignment=TA_CENTER,
        fontName='Helvetica',
        leading=12
    ))
    
    return styles


def create_title_slide(story, styles):
    """Create an attractive title slide"""
    # Add some space
    story.append(Spacer(1, 1.5 * inch))
    
    # Main title
    title = Paragraph("Research-to-Startup<br/>Pitch Deck", styles['TitleSlide'])
    story.append(title)
    
    story.append(Spacer(1, 0.3 * inch))
    
    # Subtitle
    subtitle = Paragraph(
        "Transforming Innovation into Investment Opportunity",
        styles['Subtitle']
    )
    story.append(subtitle)
    
    story.append(Spacer(1, 1 * inch))
    
    # Date and AI attribution
    date_text = Paragraph(
        f"<i>Generated by AI Agent Swarm | {datetime.now().strftime('%B %Y')}</i>",
        styles['BodyText']
    )
    story.append(date_text)
    
    story.append(PageBreak())


def create_metric_boxes(data_list, styles):
    """Create a table with metric boxes"""
    metric_data = []
    row = []
    
    for i, (label, value) in enumerate(data_list):
        # Create cell content
        cell_content = [
            Paragraph(f"<b>{value}</b>", styles['Metric']),
            Paragraph(label, styles['MetricLabel'])
        ]
        row.append(cell_content)
        
        # Create new row after 3 items
        if (i + 1) % 3 == 0:
            metric_data.append(row)
            row = []
    
    # Add remaining items
    if row:
        # Pad with empty cells
        while len(row) < 3:
            row.append('')
        metric_data.append(row)
    
    if metric_data:
        table = Table(metric_data, colWidths=[2.2 * inch] * 3)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), ColorPalette.LIGHT),
            ('GRID', (0, 0), (-1, -1), 1, ColorPalette.WHITE),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('TOPPADDING', (0, 0), (-1, -1), 15),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 15),
            ('LEFTPADDING', (0, 0), (-1, -1), 10),
            ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ]))
        return table
    return None


def format_bullet_list(items, styles, max_items=None):
    """Format a list of items as styled bullet points"""
    elements = []
    items_to_show = items[:max_items] if max_items else items
    
    for item in items_to_show:
        # Clean and format the item text
        item_text = str(item).strip()
        if item_text:
            # Remove existing bullet points or dashes
            item_text = item_text.lstrip('•-* ')
            bullet = Paragraph(f"• {item_text}", styles['BulletPoint'])
            elements.append(bullet)
    
    return elements


def create_beautiful_pitch_deck(agent_outputs: Dict[str, Any], output_path: str = "pitch_deck.pdf") -> str:
    """
    Generate a beautiful PDF pitch deck from agent outputs.
    
    Args:
        agent_outputs: Dictionary containing outputs from all agents
        output_path: Path to save the PDF file
    
    Returns:
        Path to the generated PDF file
    """
    # Create document with custom canvas
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=0.75 * inch,
        leftMargin=0.75 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch
    )
    
    # Get custom styles
    styles = get_custom_styles()
    
    # Story elements
    story = []
    
    # Extract data from agent outputs
    research_data = agent_outputs.get('research_agent', {})
    market_data = agent_outputs.get('market_agent', {})
    feasibility_data = agent_outputs.get('feasibility_agent', {})
    stakeholder_data = agent_outputs.get('stakeholder_agent', {})
    business_plan_data = agent_outputs.get('business_plan_agent', {})
    
    # Title Slide
    create_title_slide(story, styles)
    
    # ========== SLIDE 1: Problem & Opportunity ==========
    story.append(Paragraph("Problem & Opportunity", styles['SlideTitle']))
    story.append(Spacer(1, 0.3 * inch))
    
    innovations = research_data.get('innovations', [])
    domains = research_data.get('application_domains', [])
    
    if domains:
        story.append(Paragraph(
            f"Industries in <b>{', '.join(domains[:2])}</b> face critical inefficiencies and scalability challenges.",
            styles['BodyText']
        ))
        story.append(Spacer(1, 0.2 * inch))
    
    if innovations:
        story.append(Paragraph("<b>Key Innovations:</b>", styles['SectionHeading']))
        story.extend(format_bullet_list(innovations[:4], styles, max_items=4))
    
    story.append(PageBreak())
    
    # ========== SLIDE 2: Solution & Innovation ==========
    story.append(Paragraph("Solution & Innovation", styles['SlideTitle']))
    story.append(Spacer(1, 0.3 * inch))
    
    readiness_level = research_data.get('readiness_level', 0)
    
    # TRL metric box
    trl_metrics = [("Technology Readiness", f"TRL {readiness_level}/9")]
    metric_table = create_metric_boxes(trl_metrics, styles)
    if metric_table:
        story.append(metric_table)
        story.append(Spacer(1, 0.2 * inch))
    
    if innovations:
        story.append(Paragraph("<b>Core Technology:</b>", styles['SectionHeading']))
        story.extend(format_bullet_list(innovations[:5], styles, max_items=5))
    
    if domains:
        story.append(Spacer(1, 0.2 * inch))
        story.append(Paragraph(
            f"<b>Target Markets:</b> {', '.join(domains[:3])}",
            styles['BodyText']
        ))
    
    story.append(PageBreak())
    
    # ========== SLIDE 3: Market Opportunity ==========
    story.append(Paragraph("Market Opportunity", styles['SlideTitle']))
    story.append(Spacer(1, 0.3 * inch))
    
    tam = market_data.get('TAM', 'N/A')
    sam = market_data.get('SAM', 'N/A')
    som = market_data.get('SOM', 'N/A')
    
    # Market size metrics
    market_metrics = [
        ("Total Addressable Market", tam),
        ("Serviceable Addressable", sam),
        ("Serviceable Obtainable", som)
    ]
    metric_table = create_metric_boxes(market_metrics, styles)
    if metric_table:
        story.append(metric_table)
        story.append(Spacer(1, 0.3 * inch))
    
    trends = market_data.get('trends', [])
    if trends:
        story.append(Paragraph("<b>Market Trends:</b>", styles['SectionHeading']))
        story.extend(format_bullet_list(trends[:4], styles, max_items=4))
    
    story.append(PageBreak())
    
    # ========== SLIDE 4: Competitive Landscape ==========
    story.append(Paragraph("Competitive Landscape", styles['SlideTitle']))
    story.append(Spacer(1, 0.3 * inch))
    
    competitors = market_data.get('competitors', [])
    
    if competitors:
        story.append(Paragraph("<b>Key Competitors:</b>", styles['SectionHeading']))
        # Handle both string and dict competitors
        competitor_names = []
        for c in competitors[:5]:
            if isinstance(c, str):
                competitor_names.append(c)
            elif isinstance(c, dict):
                name = c.get('name', c.get('company', str(c)))
                competitor_names.append(name)
            else:
                competitor_names.append(str(c))
        story.extend(format_bullet_list(competitor_names, styles, max_items=5))
    
    story.append(Spacer(1, 0.3 * inch))
    story.append(Paragraph("<b>Our Competitive Advantages:</b>", styles['SectionHeading']))
    advantages = [
        "Novel research-based approach with proven scientific foundation",
        "Strong technical readiness for rapid market deployment",
        "Clear differentiation in target market segments",
        "Comprehensive IP protection strategy"
    ]
    story.extend(format_bullet_list(advantages, styles))
    
    story.append(PageBreak())
    
    # ========== SLIDE 5: Feasibility & Roadmap ==========
    story.append(Paragraph("Feasibility & Roadmap", styles['SlideTitle']))
    story.append(Spacer(1, 0.3 * inch))
    
    feasibility_score = feasibility_data.get('feasibility_score', 0)
    
    # Feasibility metric
    feas_metrics = [("Feasibility Score", f"{feasibility_score}/10")]
    metric_table = create_metric_boxes(feas_metrics, styles)
    if metric_table:
        story.append(metric_table)
        story.append(Spacer(1, 0.2 * inch))
    
    roadmap = feasibility_data.get('roadmap', [])
    if roadmap:
        story.append(Paragraph("<b>Development Roadmap:</b>", styles['SectionHeading']))
        story.extend(format_bullet_list(roadmap[:5], styles, max_items=5))
    
    resources = feasibility_data.get('resources', {})
    if resources:
        story.append(Spacer(1, 0.2 * inch))
        story.append(Paragraph("<b>Resource Requirements:</b>", styles['SectionHeading']))
        resource_items = [
            f"Timeline: {resources.get('time', 'N/A')}",
            f"Team Size: {resources.get('team_size', 'N/A')}",
            f"Budget: {resources.get('budget', 'N/A')}"
        ]
        story.extend(format_bullet_list(resource_items, styles))
    
    story.append(PageBreak())
    
    # ========== SLIDE 6: Risk Assessment ==========
    story.append(Paragraph("Risk Assessment & Mitigation", styles['SlideTitle']))
    story.append(Spacer(1, 0.3 * inch))
    
    risks = feasibility_data.get('risks', [])
    if risks:
        story.append(Paragraph("<b>Key Risks Identified:</b>", styles['SectionHeading']))
        story.extend(format_bullet_list(risks[:5], styles, max_items=5))
    else:
        story.append(Paragraph(
            "Comprehensive risk assessment completed with mitigation strategies in place.",
            styles['BodyText']
        ))
    
    similar_startups = feasibility_data.get('similar_startups', [])
    if similar_startups:
        story.append(Spacer(1, 0.3 * inch))
        story.append(Paragraph("<b>Market Validation - Similar Success Stories:</b>", styles['SectionHeading']))
        story.extend(format_bullet_list(similar_startups[:4], styles, max_items=4))
    
    story.append(PageBreak())
    
    # ========== SLIDE 7: Team & Stakeholders ==========
    story.append(Paragraph("Team & Stakeholders", styles['SlideTitle']))
    story.append(Spacer(1, 0.3 * inch))
    
    team_roles = stakeholder_data.get('team_roles', [])
    if team_roles:
        story.append(Paragraph("<b>Recommended Team Structure:</b>", styles['SectionHeading']))
        story.extend(format_bullet_list(team_roles[:6], styles, max_items=6))
    
    story.append(Spacer(1, 0.3 * inch))
    
    story.append(Paragraph("<b>Why This Team Wins:</b>", styles['SectionHeading']))
    team_strengths = [
        "Deep domain expertise in target markets",
        "Proven track record in technology commercialization",
        "Strong network of industry advisors and mentors",
        "Complementary skill sets across technical and business functions"
    ]
    story.extend(format_bullet_list(team_strengths, styles))
    
    story.append(PageBreak())
    
    # ========== SLIDE 8: Investor Matching ==========
    story.append(Paragraph("Investment Opportunity", styles['SlideTitle']))
    story.append(Spacer(1, 0.3 * inch))
    
    investor_matches = stakeholder_data.get('investor_matches', [])
    if investor_matches:
        story.append(Paragraph("<b>Top Investor Matches:</b>", styles['SectionHeading']))
        
        # Create detailed investor list
        for i, investor in enumerate(investor_matches[:5], 1):
            name = investor.get('name', 'Unknown')
            score = investor.get('match_score', 0)
            stage = investor.get('stage', 'Unknown')
            ticket = investor.get('ticket_size', 'Unknown')
            
            investor_text = f"<b>{i}. {name}</b> ({score*100:.0f}% match)<br/>"
            investor_text += f"   Stage: {stage} | Ticket Size: {ticket}"
            
            story.append(Paragraph(investor_text, styles['BodyText']))
            story.append(Spacer(1, 0.1 * inch))
    
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph("<b>Investment Highlights:</b>", styles['SectionHeading']))
    investment_highlights = [
        f"Large addressable market opportunity ({tam})",
        "Strong technical foundation with clear commercialization path",
        "Experienced team with proven execution capability",
        "Multiple revenue streams and monetization strategies"
    ]
    story.extend(format_bullet_list(investment_highlights, styles))
    
    story.append(PageBreak())
    
    # ========== SLIDE 9: Financial Projections ==========
    story.append(Paragraph("Business Model & Financials", styles['SlideTitle']))
    story.append(Spacer(1, 0.3 * inch))
    
    story.append(Paragraph("<b>Revenue Streams:</b>", styles['SectionHeading']))
    revenue_streams = [
        "Product licensing and subscriptions",
        "Professional services and consulting",
        "Technology partnerships and integrations",
        "Data insights and analytics services"
    ]
    story.extend(format_bullet_list(revenue_streams, styles))
    
    story.append(Spacer(1, 0.3 * inch))
    story.append(Paragraph("<b>Key Metrics & Milestones:</b>", styles['SectionHeading']))
    story.append(Paragraph(
        f"Projected market share and scaling potential driven by {len(innovations)} core innovations. "
        f"Our model captures significant value within <b>{', '.join(domains[:2]) if domains else 'key sectors'}</b> "
        "while ensuring operational efficiency and sustainable growth.",
        styles['BodyText']
    ))
    
    story.append(PageBreak())
    
    # ========== SLIDE 10: Next Steps & Call to Action ==========
    story.append(Paragraph("Next Steps", styles['SlideTitle']))
    story.append(Spacer(1, 0.3 * inch))
    
    story.append(Paragraph("<b>Immediate Action Items:</b>", styles['SectionHeading']))
    next_steps = [
        "Finalize technical prototype and validation testing",
        "Conduct comprehensive market validation with pilot customers",
        "Complete founding team recruitment and onboarding",
        "Secure seed funding round for initial market entry",
        "Establish strategic partnerships with key industry players"
    ]
    story.extend(format_bullet_list(next_steps, styles))
    
    story.append(Spacer(1, 0.4 * inch))
    story.append(Paragraph("<b>The Opportunity:</b>", styles['SectionHeading']))
    story.append(Paragraph(
        "Join us in transforming cutting-edge research into a market-leading solution. "
        "With proven technology, clear market opportunity, and the right team, "
        "we are positioned to capture significant value in a rapidly growing market.",
        styles['BodyText']
    ))
    
    story.append(Spacer(1, 0.3 * inch))
    
    # Contact/closing section
    story.append(Paragraph(
        "<b>Ready to discuss partnership opportunities?</b>",
        styles['SectionHeading']
    ))
    story.append(Paragraph(
        "Let's connect to explore how we can work together to bring this innovation to market.",
        styles['BodyText']
    ))
    
    # Build PDF with custom canvas
    doc.build(story, canvasmaker=NumberedCanvas)
    
    return output_path


def generate_slide_html(slide: Dict[str, str]) -> str:
    """Generate beautiful HTML for a single slide preview"""
    title = slide.get('title', 'Untitled')
    content = slide.get('content', '')
    
    # Convert markdown-style content to HTML
    content_html = content.replace('**', '<strong>').replace('**', '</strong>')
    content_html = content_html.replace('\n- ', '<br/>• ')
    content_html = content_html.replace('\n', '<br/>')
    
    html = f"""
    <div style="
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 40px;
        border-radius: 15px;
        margin: 20px 0;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        color: white;
    ">
        <h2 style="
            font-size: 32px;
            margin-bottom: 25px;
            font-weight: bold;
            border-bottom: 3px solid rgba(255,255,255,0.3);
            padding-bottom: 15px;
        ">{title}</h2>
        <div style="
            font-size: 16px;
            line-height: 1.8;
            color: rgba(255,255,255,0.95);
        ">{content_html}</div>
    </div>
    """
    return html
