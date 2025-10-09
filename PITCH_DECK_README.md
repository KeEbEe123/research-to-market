# Beautiful Pitch Deck Generator 🎨

## Overview

The Business Plan Agent now generates **professionally styled pitch decks** with beautiful visual design, replacing the previous LaTeX-based approach. This solution works seamlessly on **Streamlit Community Cloud** without requiring any system-level dependencies.

## Features ✨

### Professional Design Elements

1. **Custom Color Palette**
   - Deep Blue (#1E3A8A) - Primary brand color
   - Bright Blue (#3B82F6) - Secondary accents
   - Green (#10B981) - Success metrics and highlights
   - Professional gray tones for text and backgrounds

2. **Visual Components**
   - 📊 **Metric Boxes** - Eye-catching displays for key numbers (TAM, SAM, SOM, TRL, etc.)
   - 🎯 **Styled Bullet Points** - Clean, readable list formatting
   - 📄 **Page Numbers** - Professional footer with page numbering
   - 🎨 **Gradient Slide Previews** - Beautiful HTML previews in Streamlit UI

3. **Comprehensive Content**
   - 11 slides total (including title slide)
   - Problem & Opportunity
   - Solution & Innovation
   - Market Opportunity
   - Competitive Landscape
   - Feasibility & Roadmap
   - Risk Assessment & Mitigation
   - Team & Stakeholders
   - Investment Opportunity
   - Business Model & Financials
   - Next Steps & Call to Action

## Technical Implementation

### Dependencies

```python
reportlab==4.0.4  # Core PDF generation
Pillow>=10.0.0    # Image processing support
```

### Key Files

- `utils/beautiful_deck_generator.py` - Main pitch deck generator
- `agents/business_plan_agent.py` - Integration with agent workflow
- `app.py` - Streamlit UI with beautiful slide previews

### Architecture

```
Business Plan Agent
    ↓
generate_pdf_from_data()
    ↓
create_beautiful_pitch_deck()
    ↓
    ├── Custom Styles (ColorPalette, Typography)
    ├── Title Slide
    ├── Content Slides (10 slides)
    │   ├── Metric Boxes
    │   ├── Bullet Lists
    │   └── Formatted Text
    └── NumberedCanvas (Page Numbers)
```

## Usage

### In Streamlit App

The pitch deck is automatically generated when you:

1. Upload a research paper
2. Run the AI agent swarm
3. Navigate to the "Pitch Deck" tab
4. Click "📥 Download Full Pitch Deck (PDF)"

### Programmatic Usage

```python
from utils.beautiful_deck_generator import create_beautiful_pitch_deck

# Prepare agent outputs
agent_outputs = {
    'research_agent': {...},
    'market_agent': {...},
    'feasibility_agent': {...},
    'stakeholder_agent': {...}
}

# Generate beautiful PDF
pdf_path = create_beautiful_pitch_deck(agent_outputs, "output.pdf")
```

### HTML Slide Previews

```python
from utils.beautiful_deck_generator import generate_slide_html

slide = {
    'title': 'Market Opportunity',
    'content': '**TAM:** $50B\n- Growing market trends\n- Strong adoption'
}

html = generate_slide_html(slide)
# Returns beautiful gradient-styled HTML for Streamlit display
```

## Advantages Over LaTeX Approach

| Feature | LaTeX (Previous) | ReportLab (Current) |
|---------|------------------|---------------------|
| **System Dependencies** | ❌ Requires LaTeX, Pandoc | ✅ Pure Python |
| **Streamlit Cloud** | ❌ Complex setup | ✅ Works out of the box |
| **Styling Control** | ⚠️ Template-based | ✅ Full programmatic control |
| **Error Handling** | ❌ Cryptic LaTeX errors | ✅ Clear Python exceptions |
| **Maintenance** | ❌ External tools | ✅ Pure Python dependencies |
| **Preview** | ❌ Text only | ✅ Beautiful HTML previews |
| **File Size** | ~50KB+ | ✅ ~12KB (optimized) |

## Customization

### Colors

Edit the `ColorPalette` class in `beautiful_deck_generator.py`:

```python
class ColorPalette:
    PRIMARY = colors.HexColor('#YOUR_COLOR')
    SECONDARY = colors.HexColor('#YOUR_COLOR')
    ACCENT = colors.HexColor('#YOUR_COLOR')
    # ... etc
```

### Typography

Modify paragraph styles in `get_custom_styles()`:

```python
styles.add(ParagraphStyle(
    name='SlideTitle',
    fontSize=24,  # Adjust size
    fontName='Helvetica-Bold',  # Change font
    textColor=ColorPalette.PRIMARY  # Change color
))
```

### Content Structure

Edit slide generation in `create_beautiful_pitch_deck()` function:

- Add new slides
- Modify existing slide content
- Adjust layouts and spacing

## Testing

Run the test script to verify everything works:

```bash
python test_beautiful_deck.py
```

Expected output:
```
🎨 Testing Beautiful Pitch Deck Generator...
--------------------------------------------------
✅ SUCCESS! PDF generated at: test_pitch_deck.pdf
📄 File size: 12,846 bytes (12.54 KB)

🎉 The beautiful pitch deck generator is working perfectly!
```

## Deployment on Streamlit Cloud

### Requirements

Ensure `requirements.txt` includes:
```
reportlab==4.0.4
Pillow>=10.0.0
```

### Configuration

No additional configuration needed! The generator:
- ✅ Uses only Python dependencies
- ✅ Creates PDFs in temp directory
- ✅ Handles cleanup automatically
- ✅ Works in Streamlit's sandboxed environment

### Memory Considerations

- Each PDF is ~12-15KB
- Temporary files are created in system temp directory
- PDFs are loaded into memory only for download
- No persistent storage required

## Troubleshooting

### Issue: "Style already defined"
**Solution:** Fixed in v1.0 - uses custom StyleSheet1 to avoid conflicts

### Issue: PDF not generating
**Solution:** Check error logs, ensure reportlab is installed:
```bash
pip install reportlab Pillow
```

### Issue: Fonts not displaying
**Solution:** Uses system fonts (Helvetica) - available on all platforms

### Issue: Large file size
**Solution:** Current implementation is optimized (~12KB). If larger, check image inclusions.

## Future Enhancements

Potential improvements:
- [ ] Add charts and graphs (matplotlib integration)
- [ ] Custom logo/branding support
- [ ] Multiple color theme presets
- [ ] Export to PowerPoint (python-pptx)
- [ ] Interactive HTML version
- [ ] Template marketplace

## Credits

Built with:
- **ReportLab** - PDF generation
- **Streamlit** - Web interface
- **AI Agent Swarm** - Content generation

## License

Part of the Research-to-Startup AI Agent Swarm project.
