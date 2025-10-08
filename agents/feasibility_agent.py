"""
Feasibility Assessment Agent for the Research-to-Startup AI Agent Swarm.
Assesses technical feasibility, resource requirements, and development roadmap using Gemini AI.
"""

import json
from typing import Dict, List, Any
from utils.perplexity_client import assess_feasibility_with_perplexity, initialize_perplexity

def assess_feasibility(research_data: Dict[str, Any], market_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Assess feasibility of commercializing the research using Perplexity AI.
    
    Args:
        research_data: Output from research analysis agent
        market_data: Output from market intelligence agent
    
    Returns:
        Dictionary containing feasibility assessment results
    """
    # Initialize Perplexity client
    client = initialize_perplexity()
    
    # Create a summary for the feasibility assessment
    innovations = research_data.get('innovations', [])
    readiness_level = research_data.get('readiness_level', 0)
    tam = market_data.get('TAM', 'N/A')
    
    summary = f"Innovations: {', '.join(innovations)}. TRL: {readiness_level}. Market Size: {tam}."
    
    # Use Perplexity AI for feasibility assessment
    perplexity_result = assess_feasibility_with_perplexity(summary, client)
    
    # Extract resources with fallback values
    resources = perplexity_result.get("resources", {})
    if not isinstance(resources, dict):
        resources = {}
    
    # Ensure resources have default values if missing
    if not resources.get('time'):
        resources['time'] = '18-24 months'
    if not resources.get('team_size'):
        resources['team_size'] = '8-12 people'
    if not resources.get('budget'):
        resources['budget'] = '$1.5M-$2.5M'
    
    return {
        "roadmap": perplexity_result.get("roadmap", []),
        "resources": resources,
        "risks": perplexity_result.get("risks", []),
        "feasibility_score": perplexity_result.get("feasibility_score", 5),
        "similar_startups": perplexity_result.get("similar_startups", []),
        "success_factors": perplexity_result.get("success_factors", []),
        "citations": perplexity_result.get("citations", []),
        "feasibility_summary": f"Project feasibility score: {perplexity_result.get('feasibility_score', 5)}/10 with {len(perplexity_result.get('roadmap', []))} development phases."
    }

# Legacy functions removed - now using Gemini AI directly

def get_agent_voice_message(feasibility_data: Dict[str, Any]) -> str:
    """Generate human-readable voice message for visualization."""
    score = feasibility_data.get('feasibility_score', 0)
    resources = feasibility_data.get('resources', {})
    roadmap = feasibility_data.get('roadmap', [])
    
    message = f"⚙️ Feasibility Assessment Complete!\n\n"
    message += f"Project feasibility score: {score}/10. "
    message += f"Development timeline: {resources.get('time', 'N/A')} with {resources.get('team_size', 'N/A')} team. "
    message += f"Budget requirement: {resources.get('budget', 'N/A')}. "
    message += f"Roadmap includes {len(roadmap)} key milestones."
    
    return message

def run_feasibility_agent(research_data: Dict[str, Any], market_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Main function to run the feasibility assessment agent.
    
    Args:
        research_data: Output from research analysis agent
        market_data: Output from market intelligence agent
    
    Returns:
        Complete feasibility assessment results with voice message
    """
    feasibility_result = assess_feasibility(research_data, market_data)
    voice_message = get_agent_voice_message(feasibility_result)
    
    return {
        "agent_name": "Feasibility Assessment Agent",
        "status": "completed",
        "output": feasibility_result,
        "voice_message": voice_message,
        "timestamp": "2024-01-01T10:10:00Z"
    }
