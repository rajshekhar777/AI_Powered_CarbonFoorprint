import collections
import collections.abc
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def add_title_slide(prs, title, subtitle):
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(3, 12, 27) # Dark Navy #030C1B
    
    title_shape = slide.shapes.title
    subtitle_shape = slide.placeholders[1]

    title_shape.text = title
    title_shape.text_frame.paragraphs[0].font.color.rgb = RGBColor(248, 250, 252)
    title_shape.text_frame.paragraphs[0].font.name = 'Outfit'
    title_shape.text_frame.paragraphs[0].font.size = Pt(44)
    title_shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    subtitle_shape.text = subtitle
    subtitle_shape.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 245, 212) # Cyan #00F5D4
    subtitle_shape.text_frame.paragraphs[0].font.name = 'Outfit'
    subtitle_shape.text_frame.paragraphs[0].font.size = Pt(24)
    subtitle_shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

def add_content_slide(prs, title, content_bullets):
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(3, 12, 27)
    
    title_shape = slide.shapes.title
    title_shape.text = title
    title_shape.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 245, 212)
    
    body_shape = slide.placeholders[1]
    tf = body_shape.text_frame
    tf.clear()
    
    for bullet in content_bullets:
        p = tf.add_paragraph()
        p.text = bullet
        p.font.color.rgb = RGBColor(248, 250, 252)
        p.font.size = Pt(20)

def add_architecture_slide(prs):
    slide_layout = prs.slide_layouts[5] # Title only
    slide = prs.slides.add_slide(slide_layout)
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(3, 12, 27)
    
    title_shape = slide.shapes.title
    title_shape.text = "System Architecture"
    title_shape.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 245, 212)
    
    shapes = slide.shapes
    
    # UI Layer
    ui_shape = shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1), Inches(2), Inches(2), Inches(3))
    ui_shape.fill.solid()
    ui_shape.fill.fore_color.rgb = RGBColor(5, 17, 36)
    ui_shape.text = "Streamlit UI\n\n- Dashboard\n- Real-Time Monitoring\n- AI Data Refinement"
    
    # Core Logic
    core_shape = shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4), Inches(2), Inches(2.5), Inches(3))
    core_shape.fill.solid()
    core_shape.fill.fore_color.rgb = RGBColor(10, 28, 54)
    core_shape.text = "Core Backend Layer\n\n- Data Science Models\n- StatsModels / SciKit\n- Data Processing"
    
    # External Connectors
    ext_shape = shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(2), Inches(2), Inches(1.2))
    ext_shape.fill.solid()
    ext_shape.fill.fore_color.rgb = RGBColor(0, 100, 100)
    ext_shape.text = "OPC UA Client\n(Industrial Protocol)"
    
    ai_shape = shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(3.5), Inches(2), Inches(1.5))
    ai_shape.fill.solid()
    ai_shape.fill.fore_color.rgb = RGBColor(100, 0, 100)
    ai_shape.text = "AI Services\n- OpenAI Assistant\n- MCP Client"
    
def add_class_diagram_slide(prs):
    slide_layout = prs.slide_layouts[5]
    slide = prs.slides.add_slide(slide_layout)
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(3, 12, 27)
    
    title_shape = slide.shapes.title
    title_shape.text = "Class & Module Diagram"
    title_shape.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 245, 212)
    
    shapes = slide.shapes
    
    # app.py
    app_shape = shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4), Inches(1.5), Inches(2), Inches(0.8))
    app_shape.fill.solid()
    app_shape.fill.fore_color.rgb = RGBColor(20, 20, 20)
    app_shape.text = "app.py\n(Main Entrypoint)"
    
    # Views
    view_shape = shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1), Inches(3), Inches(2.5), Inches(2))
    view_shape.fill.solid()
    view_shape.fill.fore_color.rgb = RGBColor(40, 40, 40)
    view_shape.text = "Views (src/views)\n----------------\n- dashboard.py\n- real_time.py\n- refinement.py"
    
    # Services
    srv_shape = shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.5), Inches(3), Inches(2), Inches(1.5))
    srv_shape.fill.solid()
    srv_shape.fill.fore_color.rgb = RGBColor(40, 40, 40)
    srv_shape.text = "Services\n---------\n- opcua_client.py\n- chat_assistant.py"
    
    # Config
    cfg_shape = shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.5), Inches(3), Inches(1.5), Inches(1))
    cfg_shape.fill.solid()
    cfg_shape.fill.fore_color.rgb = RGBColor(40, 40, 40)
    cfg_shape.text = "Config\n--------\n- config/"

def create_presentation():
    prs = Presentation()
    
    add_title_slide(prs, "AI-Powered Carbon Footprint Optimizer", "Project Overview & Architecture")
    
    add_content_slide(prs, "Project Overview", [
        "A robust Streamlit application designed for sustainability.",
        "Provides CO2 Footprint Analysis using data science and ML models.",
        "Integrates with industrial systems via OPC UA for real-time monitoring.",
        "Features an AI Chat Assistant and Model Context Protocol (MCP) Client.",
        "Refines Data mapping processes using AI for optimal insights."
    ])
    
    add_architecture_slide(prs)
    add_class_diagram_slide(prs)
    
    add_title_slide(prs, "Thank You", "Let's Optimize the Future")
    
    prs.save("AI_CarbonFootprint_Optimization_Overview.pptx")
    print("Presentation created successfully as AI_CarbonFootprint_Optimization_Overview.pptx")

if __name__ == "__main__":
    create_presentation()
