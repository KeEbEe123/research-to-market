import os
import json
import logging
import requests
from typing import Dict, Any
from dotenv import load_dotenv
# Try importing the Perplexity SDK (optional)

load_dotenv();
try:
    from perplexity import Perplexity
except ImportError:
    Perplexity = None

# --------------------------------------------
# Basic setup
# --------------------------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

DEMO_MODE = False
DEFAULT_MODEL = "sonar"  # Use sonar for online search capabilities
SEARCH_MODEL = "sonar"  # Perplexity's search-enabled model

# --------------------------------------------
# Initialization
# --------------------------------------------
def initialize_perplexity():
    """
    Initializes Perplexity client.
    If PERPLEXITY_API_KEY is not found, demo mode is enabled.
    """
    global DEMO_MODE
    api_key = os.getenv("PERPLEXITY_API_KEY")

    if not api_key:
        DEMO_MODE = True
        logger.warning("⚠️ PERPLEXITY_API_KEY not found. Running in DEMO mode.")
        return None

    if Perplexity:
        logger.info("✅ Perplexity SDK initialized.")
        return Perplexity(api_key=api_key)

    logger.info("✅ Using raw HTTP for Perplexity API.")
    return {"api_key": api_key}


# --------------------------------------------
# Core call function
# --------------------------------------------
def call_perplexity(prompt: str, client, model_name: str = DEFAULT_MODEL, enable_search: bool = True) -> tuple:
    """
    Calls the Perplexity chat completion API with a given prompt.
    Returns a tuple of (text_response, citations).
    
    Args:
        prompt: The prompt to send to Perplexity
        client: The initialized Perplexity client
        model_name: The model to use (default: sonar for search)
        enable_search: Whether to enable web search (only works with sonar models)
    
    Returns:
        tuple: (response_text, list_of_citations)
    """
    if DEMO_MODE or client is None:
        logger.warning("Demo mode active — returning mock response.")
        return (generate_mock_response(prompt), [])

    try:
        logger.info(f"Calling Perplexity model: {model_name} (search: {enable_search})")

        # --- SDK method ---
        if Perplexity and isinstance(client, Perplexity):
            response = client.chat.completions.create(
                model=model_name,
                messages=[{"role": "user", "content": prompt}],
            )
            text = response.choices[0].message.content
            citations = getattr(response, 'citations', [])
            return (text, citations)

        # --- HTTP fallback ---
        api_key = client.get("api_key")
        url = "https://api.perplexity.ai/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }
        
        # Build request body with search options
        body = {
            "model": model_name,
            "messages": [{"role": "user", "content": prompt}],
        }
        
        # Enable search domain for sonar models
        if enable_search and "sonar" in model_name:
            body["search_domain_filter"] = None  # Search all domains
            body["search_recency_filter"] = "month"  # Get recent data
            logger.info("🔍 Web search enabled for real-time data")

        resp = requests.post(url, headers=headers, json=body, timeout=60)
        resp.raise_for_status()
        resp_json = resp.json()
        
        # Extract text and citations
        text = resp_json["choices"][0]["message"]["content"]
        citations = resp_json.get("citations", [])
        
        # Log if citations are available
        if citations:
            logger.info(f"📚 Retrieved {len(citations)} citations")
        
        return (text, citations)

    except Exception as e:
        logger.error(f"Error calling Perplexity API: {e}")
        return (generate_mock_response(prompt), [])


# --------------------------------------------
# JSON extraction utility
# --------------------------------------------
def extract_json_from_text(text: str) -> Dict[str, Any]:
    """
    Attempts to safely extract JSON content from model output.
    Handles markdown-wrapped JSON blocks and comments.
    """
    try:
        # Extract JSON from markdown code blocks
        if "```json" in text:
            start = text.find("```json") + len("```json")
            end = text.find("```", start)
            text = text[start:end].strip()
        elif "```" in text:
            start = text.find("```") + 3
            end = text.find("```", start)
            text = text[start:end].strip()

        # Remove JavaScript-style comments that Perplexity sometimes adds
        import re
        # Remove single-line comments (// ...)
        text = re.sub(r'//.*?(?=\n|$)', '', text)
        # Remove multi-line comments (/* ... */)
        text = re.sub(r'/\*.*?\*/', '', text, flags=re.DOTALL)
        
        # Try to parse the cleaned JSON
        result = json.loads(text)
        logger.info(f"✅ Successfully parsed JSON response: {list(result.keys())}")
        return result
        
    except json.JSONDecodeError as e:
        logger.warning(f"⚠️ Could not parse response as JSON: {e}")
        logger.warning(f"Response text (first 300 chars): {text[:300]}...")
        
        # Try one more time with more aggressive cleaning
        try:
            # Remove trailing commas before closing brackets
            text = re.sub(r',\s*([}\]])', r'\1', text)
            result = json.loads(text)
            logger.info(f"✅ Successfully parsed JSON after cleaning: {list(result.keys())}")
            return result
        except:
            logger.error("❌ JSON parsing failed even after cleaning")
            return {}
            
    except Exception as e:
        logger.error(f"❌ Unexpected error in JSON extraction: {e}")
        return {}


# --------------------------------------------
# Demo / mock response
# --------------------------------------------
def generate_mock_response(prompt: str) -> str:
    """Simple fallback when API is unavailable."""
    mock_data = {
        "innovations": ["Example innovation A", "Example innovation B"],
        "readiness_level": 5,
        "application_domains": ["Healthcare", "Automation"],
        "technical_summary": "This is a simulated AI response for demo purposes.",
        "market_size": "Estimated $5B market potential.",
        "target_users": ["SMEs", "Startups"],
        "competitors": ["ExampleCorp", "DemoTech"],
        "business_plan": {
            "overview": "Mock plan summary.",
            "revenue_model": "Subscription-based.",
            "stakeholders": ["Investors", "Customers"]
        },
    }
    return json.dumps(mock_data, indent=2)


# --------------------------------------------
# Specialized analysis functions
# --------------------------------------------
def analyze_research_with_perplexity(text: str, client) -> Dict[str, Any]:
    prompt = f"""
Analyze the following research paper and return a JSON with:
- innovations (list)
- readiness_level (1-9)
- application_domains (list)
- technical_summary (string)

Research Text:
{text[:3000]}
"""
    response, citations = call_perplexity(prompt, client, enable_search=False)  # No search needed for research analysis
    result = extract_json_from_text(response)
    result['citations'] = citations
    return result


def analyze_market_with_perplexity(summary: str, client) -> Dict[str, Any]:
    prompt = f"""
You are a market research analyst with access to real-time market data. 
Search the web and analyze the current market for the following innovation:

{summary}

Provide a comprehensive market analysis in JSON format with:
- TAM (total addressable market as a string, e.g., "$54.8B" or "$50-60B")
- SAM (serviceable addressable market as a string, e.g., "$10B" or "$8-12B")
- SOM (serviceable obtainable market as a string, e.g., "$500M" or "$300-700M")
- market_size (overall market size as a string)
- target_users (list of specific target user segments)
- competitors (list of actual competitor company names currently in this space)
- trends (list of current market trends based on recent data)
- growth_rate (estimated market growth rate as a string, e.g., "25% CAGR")
- unique_value_proposition (what makes this innovation unique)

IMPORTANT: Use simple string values for TAM/SAM/SOM, not nested objects.

Use real market research data and current information. Be specific with numbers and company names.

IMPORTANT: Respond ONLY with valid JSON. 
- Do NOT include comments (// or /* */)
- Do NOT add explanatory text outside the JSON
- Use only standard JSON format
"""
    # Use search-enabled model for real-time market data
    response, citations = call_perplexity(prompt, client, model_name=SEARCH_MODEL, enable_search=True)
    result = extract_json_from_text(response)
    result['citations'] = citations
    
    # Provide fallback values if keys are missing
    if not result or len(result) == 0:
        logger.warning("Using fallback market data")
        result = {
            "market_size": "$10B+",
            "target_users": ["Enterprise customers", "SMBs", "Consumers"],
            "competitors": ["TechCorp", "InnovateCo", "MarketLeader"],
            "unique_value_proposition": "Novel approach with strong differentiation",
            "TAM": "$50B",
            "SAM": "$10B",
            "SOM": "$500M",
            "trends": ["Digital transformation", "AI adoption", "Market consolidation"]
        }
    
    return result


def assess_feasibility_with_perplexity(summary: str, client) -> Dict[str, Any]:
    prompt = f"""
You are a startup consultant with access to real-time startup and industry data.
Search the web for similar projects, funding information, and development timelines.

Assess the technical and financial feasibility for:
{summary}

Provide a detailed assessment in JSON format with:
- technical_feasibility (detailed string assessment based on current technology landscape)
- financial_feasibility (assessment based on current funding environment)
- risks (list of specific risks based on market research)
- challenges (list of challenges similar startups have faced)
- roadmap (list of 5-7 realistic development milestones with timeframes)
- resources (object with: time estimate, team_size needed, budget range with currency)
- feasibility_score (number 1-10 based on analysis)
- similar_startups (list of companies that have attempted similar ventures)
- success_factors (key factors for success based on industry data)

Use current market data and real examples where possible.

IMPORTANT: Respond ONLY with valid JSON.
- Do NOT include comments (// or /* */)
- Do NOT add explanatory text outside the JSON
- Use only standard JSON format
"""
    # Use search-enabled model for real-time feasibility data
    response, citations = call_perplexity(prompt, client, model_name=SEARCH_MODEL, enable_search=True)
    result = extract_json_from_text(response)
    result['citations'] = citations
    
    # Provide fallback values if keys are missing
    if not result or len(result) == 0:
        logger.warning("Using fallback feasibility data")
        result = {
            "technical_feasibility": "Achievable with current technology",
            "financial_feasibility": "Viable with appropriate funding",
            "risks": [
                "Technical complexity",
                "Market competition",
                "Regulatory requirements",
                "Resource constraints",
                "Timeline pressure"
            ],
            "challenges": [
                "Scaling production",
                "Talent acquisition",
                "Market adoption"
            ],
            "roadmap": [
                "Technical validation (Q1)",
                "MVP development (Q2)",
                "Beta testing (Q3)",
                "Product refinement (Q4)",
                "Market launch (Q1 next year)",
                "Scale operations (Q2 next year)"
            ],
            "resources": {
                "time": "18-24 months",
                "team_size": "8-12 people",
                "budget": "$1.5M-$2.5M"
            },
            "feasibility_score": 7
        }
    
    return result


def identify_stakeholders_with_perplexity(summary: str, client) -> Dict[str, Any]:
    prompt = f"""
List all possible stakeholders for the following business or research idea.
Return JSON with:
- stakeholders (list)
- their_roles (map stakeholder -> short role)

Idea Summary:
{summary}
"""
    response, citations = call_perplexity(prompt, client)
    result = extract_json_from_text(response)
    result['citations'] = citations
    return result


def generate_business_plan_with_perplexity(summary: str, client) -> Dict[str, Any]:
    prompt = f"""
You are a startup advisor with access to real-time business and funding data.
Search the web for successful business models, funding trends, and go-to-market strategies in this space.

Write a comprehensive startup business plan for:
{summary}

Provide a detailed plan in JSON format with:
- overview (comprehensive business overview)
- problem_statement (what problem this solves)
- solution (how the innovation addresses the problem)
- target_market (specific market segments with data)
- revenue_model (realistic revenue streams based on industry standards)
- go_to_market_strategy (tactical approach based on similar successful startups)
- funding_requirements (specific funding needs and uses)
- competitive_advantages (what makes this unique)
- exit_strategy (potential exit opportunities)
- slides (array of 7 pitch deck slides with title and content for each)

Use real market examples and current business trends.

IMPORTANT: Respond ONLY with valid JSON.
- Do NOT include comments (// or /* */)
- Do NOT add explanatory text outside the JSON  
- Use only standard JSON format
"""
    # Use search-enabled model for real-time business data
    response, citations = call_perplexity(prompt, client, model_name=SEARCH_MODEL, enable_search=True)
    result = extract_json_from_text(response)
    result['citations'] = citations
    return result


# --------------------------------------------
# ✅ Shared singleton instance (plug and play)
# --------------------------------------------
perplexity_client = initialize_perplexity()
