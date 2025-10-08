# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

This is the **Research-to-Startup AI Agent Swarm** - a sequential multi-agent pipeline that transforms research papers into investor-ready pitch decks using AI. The project was developed for the GDG Cloud Mumbai Build and Grow AI hackathon.

## Core Architecture

### Sequential Agent Pipeline
The system uses 5 specialized AI agents that work in sequence, each building upon the previous agent's output:

1. **Research Analysis Agent** (`agents/research_agent.py`) - Extracts innovations, assesses technical readiness (TRL 1-9), identifies application domains
2. **Market Intelligence Agent** (`agents/market_agent.py`) - Estimates TAM/SAM/SOM, identifies trends, analyzes competitive landscape  
3. **Feasibility Assessment Agent** (`agents/feasibility_agent.py`) - Creates development roadmap, calculates resource needs, identifies risks
4. **Stakeholder Matching Agent** (`agents/stakeholder_agent.py`) - Uses scoring algorithm to match with suitable investors, recommends team composition
5. **Business Plan Generator Agent** (`agents/business_plan_agent.py`) - Creates comprehensive pitch deck with 7 structured sections

### AI Integration Architecture
- **Primary AI**: Perplexity Sonar (search-enabled model for real-time market data)
- **Client**: `utils/perplexity_client.py` handles all AI interactions with web search capabilities
- **Search Features**: 
  - Real-time web search for market data, competitor analysis, and funding information
  - Citation tracking for transparency
  - Recent data prioritization (last month)
- **Alternative**: `utils/gemini_client.py` available as fallback option
- **Mode Detection**: System automatically detects available API keys and switches between production/demo modes

### Data Flow
```
Research Text → Research Agent → Market Agent → Feasibility Agent → Stakeholder Agent → Business Plan Agent → Pitch Deck PDF
```

Each agent passes structured JSON data to the next agent in the pipeline.

## Development Commands

### Setup and Installation
```bash
# Install dependencies
pip install -r requirements.txt

# Set up Gemini API key (optional - works in demo mode without)
$env:GEMINI_API_KEY="your-api-key-here"  # PowerShell
# or
set GEMINI_API_KEY=your-api-key-here     # Command Prompt

# Primary: Set up Perplexity API key (for real-time market intelligence)
$env:PERPLEXITY_API_KEY="your-perplexity-key"

# Get your key from: https://www.perplexity.ai/settings/api

# Alternative: Set up Gemini API key
$env:GEMINI_API_KEY="your-gemini-key-here"
```

### Running the Application
```bash
# Start the Streamlit application
streamlit run app.py

# The app will be available at http://localhost:8501
```

### Testing
```bash
# Test all components
python test_app.py

# Test Gemini API connection specifically
python test_gemini_connection.py

# Test individual agent (example)
python -c "from agents.research_agent import run_research_agent; print(run_research_agent('sample text'))"
```

### API Key Management
```bash
# Get Gemini API key from: https://makersuite.google.com/app/apikey
# Verify API connection
python verify_gemini.py
```

## Key Components

### Agent System
- **Sequential Processing**: Agents run one after another, each using the previous agent's output
- **Structured Output**: Each agent returns JSON with `agent_name`, `status`, `output`, `voice_message`, `timestamp`
- **Voice Messages**: Human-readable explanations for UI visualization
- **Error Handling**: Graceful fallback to demo responses if AI calls fail

### Utility Modules
- **PDF Processing**: `utils/parser.py` - PyPDF2-based text extraction with validation
- **Investor Matching**: `utils/matcher.py` - Scoring algorithm (0-1 scale) based on focus, stage, geography, ticket size
- **Pitch Deck Generation**: `utils/deck_generator.py` - ReportLab-based PDF creation
- **AI Clients**: Gemini and Perplexity integrations with comprehensive logging

### Investor Matching Algorithm
The stakeholder agent uses a sophisticated scoring system:
- **+0.4 points**: Focus area matches project domain
- **+0.3 points**: Investment stage fits project TRL level
- **+0.2 points**: Geographic alignment
- **+0.1 points**: Ticket size covers funding needs

Scores are capped at 1.0 and investors are ranked by match score.

### Technology Readiness Levels (TRL)
- **TRL 1-3**: Basic research → Recommended for Seed investors
- **TRL 4-6**: Development/prototype → Suitable for Seed/Series A
- **TRL 7-9**: Commercial-ready → Ready for Series A/B

## Configuration

### Environment Variables
```bash
PERPLEXITY_API_KEY=your-perplexity-key   # Primary: For real-time market intelligence with web search
GEMINI_API_KEY=your-gemini-key           # Alternative: For AI features without search
GEMINI_MODE=demo                         # Force demo mode for testing
```

### Application Settings (config.py)
```python
MAX_TEXT_LENGTH = 10000        # Maximum input text length
MAX_PDF_PAGES = 50            # Maximum PDF pages to process
AGENT_PROCESSING_DELAY = 1    # Seconds between agent steps
DEFAULT_OUTPUT_DIR = "output"  # PDF output directory
```

## Development Patterns

### Agent Development
When creating new agents, follow this pattern:
```python
def run_agent_name(input_data) -> Dict[str, Any]:
    # Process input using AI
    analysis_result = analyze_with_ai(input_data)
    voice_message = generate_voice_message(analysis_result)
    
    return {
        "agent_name": "Agent Name",
        "status": "completed",
        "output": analysis_result,
        "voice_message": voice_message,
        "timestamp": current_timestamp
    }
```

### AI Client Usage
```python
from utils.gemini_client import call_gemini, analyze_research_with_gemini

# Direct API call
response = call_gemini("Your prompt here")

# Specialized analysis
result = analyze_research_with_gemini(research_text)
```

### Error Handling
The system is designed to be resilient:
- AI failures fall back to demo mode
- JSON parsing errors use fallback data structures
- Missing files trigger graceful error messages
- Invalid inputs are validated and rejected with helpful messages

## File Structure Significance

### Core Application
- `app.py` - Main Streamlit interface with 3-step wizard (upload → processing → insights)
- `config.py` - Centralized configuration management

### Agent Directory
- Each agent is a standalone module with clear input/output contracts
- Agents can be developed and tested independently
- New agents can be added by following the established pattern

### Utils Directory
- `gemini_client.py` - Primary AI integration with comprehensive logging
- `perplexity_client.py` - Alternative AI provider
- `parser.py` - Text/PDF processing utilities
- `matcher.py` - Investor scoring and team recommendation logic
- `deck_generator.py` - PDF generation for pitch decks

### Data Directory
- `investors.json` - Curated investor database for matching algorithm
- Easily extensible with additional investor data

## Working with This Codebase

### Common Development Tasks
1. **Adding New Investors**: Modify `data/investors.json` with new investor entries
2. **Enhancing AI Prompts**: Update prompt templates in `utils/gemini_client.py`
3. **Adding New Agents**: Create new agent module in `agents/` following the established pattern
4. **Modifying UI**: Update `app.py` Streamlit interface and custom CSS
5. **Testing Changes**: Use `test_app.py` and `test_gemini_connection.py`

### AI Model Integration
- **Primary Provider**: Perplexity with web search for real-time market data
  - Uses `sonar` model with search capabilities
  - Retrieves actual competitor names, market trends, and funding information
  - Search recency filter prioritizes data from the last month
  - Citations logged for transparency
- **Fallback Provider**: Gemini for static AI analysis
- **Demo Mode**: Ensures app always works without API keys with fallback data
- **Logging**: Full transparency for debugging AI interactions and search queries
- **JSON Parsing**: Handles various response formats with intelligent fallbacks

### Deployment Considerations
- Environment variables for API keys
- Demo mode allows deployment without API costs
- PDF generation requires ReportLab dependencies
- Streamlit handles file uploads and user sessions

This architecture enables rapid development of new features while maintaining reliability and clear separation of concerns between data processing, AI analysis, and user interface components.