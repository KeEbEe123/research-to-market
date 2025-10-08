"""
Market Intelligence Agent for the Research-to-Startup AI Agent Swarm.
Analyzes market potential, trends, and competitive landscape using Gemini AI.
"""

import json
from typing import Dict, List, Any
from utils.perplexity_client import analyze_market_with_perplexity, initialize_perplexity

def extract_market_value(market_data: Any) -> str:
    """
    Extract the actual market value from complex nested structures.
    
    Args:
        market_data: Can be a string, dict, number, or other type
    
    Returns:
        String representation of the market value
    """
    # Handle None
    if market_data is None:
        return "N/A"
    
    # Handle simple string
    if isinstance(market_data, str):
        return market_data
    
    # Handle numbers (convert to string with appropriate formatting)
    if isinstance(market_data, (int, float)):
        # If it's a decimal less than 10, assume it's a percentage or multiplier
        if 0 < market_data < 10:
            return f"{market_data*100:.1f}%"  # e.g., 0.5 -> "50.0%"
        else:
            return f"${market_data:,.0f}"  # e.g., 54832.3 -> "$54,832"
    
    # Handle dictionary structures
    if isinstance(market_data, dict):
        # Try common patterns that Perplexity uses
        
        # Pattern 1: {"amount": X, "currency": "USD billion", "year": 2030}
        if 'amount' in market_data and 'currency' in market_data:
            amount = market_data['amount']
            currency = market_data.get('currency', '')
            year = market_data.get('year', '')
            
            if year:
                return f"${amount}{currency.replace('USD', '').strip()} ({year})"
            else:
                return f"${amount} {currency.replace('USD', '').strip()}"
        
        # Pattern 2: {"value": X, ...}
        if 'value' in market_data:
            return str(market_data['value'])
        
        # Pattern 3: Try to get the first value from any key
        if len(market_data) > 0:
            first_key = list(market_data.keys())[0]
            first_value = market_data[first_key]
            # Recursively extract if nested
            return extract_market_value(first_value)
        
        return "N/A"
    
    # Handle lists (take first element)
    if isinstance(market_data, list) and len(market_data) > 0:
        return extract_market_value(market_data[0])
    
    # Fallback: convert to string
    return str(market_data)

def extract_competitor_names(competitors: List[Any]) -> List[str]:
    """
    Safely extract competitor names from a list that might contain strings or dictionaries.
    
    Args:
        competitors: List that might contain strings or dictionaries with competitor info
    
    Returns:
        List of competitor names as strings
    """
    competitor_names = []
    for competitor in competitors:
        if isinstance(competitor, str):
            competitor_names.append(competitor)
        elif isinstance(competitor, dict):
            # Try common keys for competitor names
            name = competitor.get('name') or competitor.get('company') or competitor.get('competitor')
            if name:
                competitor_names.append(str(name))
        else:
            # Convert any other type to string
            competitor_names.append(str(competitor))
    return competitor_names

def analyze_market_intelligence(research_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Analyze market potential based on research innovations using Perplexity AI.
    
    Args:
        research_data: Output from research analysis agent
    
    Returns:
        Dictionary containing market analysis results
    """
    innovations = research_data.get('innovations', [])
    domains = research_data.get('application_domains', [])
    
    # Initialize Perplexity client
    client = initialize_perplexity()
    
    # Create a summary for the market analysis
    summary = f"Innovations: {', '.join(innovations)}. Application domains: {', '.join(domains)}."
    
    # Use Perplexity AI for market analysis
    perplexity_result = analyze_market_with_perplexity(summary, client)
    
    # Extract market data from Perplexity response
    tam_raw = perplexity_result.get("TAM") or perplexity_result.get("market_size", "N/A")
    sam_raw = perplexity_result.get("SAM", "N/A")
    som_raw = perplexity_result.get("SOM", "N/A")
    
    # Handle nested structures (Perplexity sometimes returns objects)
    tam_value = extract_market_value(tam_raw)
    sam_value = extract_market_value(sam_raw)
    som_value = extract_market_value(som_raw)
    
    trends = perplexity_result.get("trends", [])
    competitors = perplexity_result.get("competitors", [])
    
    # Extract citations if available
    citations = perplexity_result.get("citations", [])
    
    return {
        "TAM": tam_value,
        "SAM": sam_value,
        "SOM": som_value,
        "trends": trends if isinstance(trends, list) else [],
        "competitors": competitors if isinstance(competitors, list) else [],
        "citations": citations if isinstance(citations, list) else [],
        "market_summary": f"Total addressable market of {tam_value} with {len(trends)} key trends and {len(competitors)} major competitors."
    }

# Legacy functions removed - now using Gemini AI directly

def get_agent_voice_message(market_data: Dict[str, Any]) -> str:
    """Generate human-readable voice message for visualization."""
    tam = market_data.get('TAM', 'N/A')
    trends = market_data.get('trends', [])
    competitors = market_data.get('competitors', [])
    
    # Safely extract competitor names
    competitor_names = extract_competitor_names(competitors)
    
    message = f"📊 Market Analysis Complete!\n\n"
    message += f"The global market opportunity is estimated at {tam} with strong growth potential. "
    message += f"Key trends include {trends[0] if trends else 'digital transformation'} and {trends[1] if len(trends) > 1 else 'sustainability'}. "
    message += f"Major competitors include {', '.join(competitor_names[:2]) if competitor_names else 'established players'}."
    
    return message

def run_market_agent(research_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Main function to run the market intelligence agent.
    
    Args:
        research_data: Output from research analysis agent
    
    Returns:
        Complete market analysis results with voice message
    """
    market_result = analyze_market_intelligence(research_data)
    voice_message = get_agent_voice_message(market_result)
    
    return {
        "agent_name": "Market Intelligence Agent",
        "status": "completed",
        "output": market_result,
        "voice_message": voice_message,
        "timestamp": "2024-01-01T10:05:00Z"
    }
