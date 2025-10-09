"""
Business Plan Generator Agent for the Research-to-Startup AI Agent Swarm.
Generates comprehensive pitch deck slides and exports to LaTeX PDF.
"""

import json
import os
import tempfile
from typing import Dict, List, Any
from utils.perplexity_client import generate_business_plan_with_perplexity, initialize_perplexity
from utils.beautiful_deck_generator import create_beautiful_pitch_deck


# -----------------------------
# Helper Functions
# -----------------------------

def extract_competitor_names(competitors: List[Any]) -> List[str]:
    """Safely extract competitor names from mixed list of strings/dicts."""
    names = []
    for c in competitors:
        if isinstance(c, str):
            names.append(c)
        elif isinstance(c, dict):
            for key in ["name", "company", "competitor"]:
                if key in c:
                    names.append(str(c[key]))
                    break
        else:
            names.append(str(c))
    return names


def create_pitch_deck_slides(research_data: Dict[str, Any], market_data: Dict[str, Any],
                             feasibility_data: Dict[str, Any], stakeholder_data: Dict[str, Any]) -> List[Dict[str, str]]:
    """Generate structured slides for pitch deck."""
    innovations = research_data.get("innovations", [])
    domains = research_data.get("application_domains", [])
    readiness = research_data.get("readiness_level", 0)
    roadmap = feasibility_data.get("roadmap", [])
    risks = feasibility_data.get("risks", [])
    tam, sam, som = (market_data.get(k, "N/A") for k in ("TAM", "SAM", "SOM"))
    trends = market_data.get("trends", [])
    competitors = extract_competitor_names(market_data.get("competitors", []))
    investors = stakeholder_data.get("investor_matches", [])
    team = stakeholder_data.get("team_roles", [])

    # Build formatted lists outside f-strings to avoid backslash issues
    innovations_list = ''.join(f'- {i}\n' for i in innovations[:3])
    innovations_full = ''.join(f'- {i}\n' for i in innovations[:5])
    trends_list = ''.join(f'- {t}\n' for t in trends[:5])
    roadmap_list = ''.join(f'- {m}\n' for m in roadmap[:5])
    risks_list = ''.join(f'- {r}\n' for r in risks[:5])
    team_list = ''.join(f'- {r}\n' for r in team[:5])
    investors_list = ''.join(f'- {i.get("name", "Unknown")} ({int(i.get("match_score", 0)*100)}%)\n' for i in investors[:3])
    
    slides = [
        {
            "title": "Problem & Opportunity",
            "content": f"""
Industries in **{', '.join(domains[:2] or ['multiple sectors'])}** face inefficiencies and scalability challenges.

Our research introduces {len(innovations)} breakthrough innovations addressing these gaps:
{innovations_list}
"""
        },
        {
            "title": "Solution & Innovation",
            "content": f"""
We present a **TRL {readiness}/9** technology built on:
{innovations_full}
This enables faster deployment and reduced costs across {', '.join(domains[:3] or ['industries'])}.
"""
        },
        {
            "title": "Market Opportunity",
            "content": f"""
- **TAM:** {tam}
- **SAM:** {sam}
- **SOM:** {som}

Market trends:
{trends_list}

Key competitors: {', '.join(competitors[:5]) or 'N/A'}.
"""
        },
        {
            "title": "Feasibility & Roadmap",
            "content": f"""
Feasibility Score: **{feasibility_data.get('feasibility_score', 'N/A')}/10**

Development roadmap:
{roadmap_list}

Risks:
{risks_list}
"""
        },
        {
            "title": "Stakeholders & Investors",
            "content": f"""
Core team roles:
{team_list}

Top investors:
{investors_list}
"""
        },
        {
            "title": "Financial & Business Summary",
            "content": f"""
Projected market share and scaling potential driven by {len(innovations)} innovations.

Our model captures significant value within **{', '.join(domains[:2] or ['key sectors'])}** while ensuring cost efficiency.
"""
        }
    ]
    return slides


# -----------------------------
# PDF Generator (Beautiful Deck)
# -----------------------------

def generate_pdf_from_data(research_data: Dict[str, Any], market_data: Dict[str, Any],
                           feasibility_data: Dict[str, Any], stakeholder_data: Dict[str, Any]) -> str:
    """Generate a beautiful PDF pitch deck using reportlab."""
    try:
        # Prepare agent outputs in expected format
        agent_outputs = {
            'research_agent': research_data,
            'market_agent': market_data,
            'feasibility_agent': feasibility_data,
            'stakeholder_agent': stakeholder_data,
        }
        
        # Generate temporary file path
        temp_dir = tempfile.gettempdir()
        output_pdf = os.path.join(temp_dir, f"pitch_deck_{os.getpid()}.pdf")
        
        # Create beautiful pitch deck
        create_beautiful_pitch_deck(agent_outputs, output_pdf)
        
        return output_pdf
    except Exception as e:
        print(f"⚠️ PDF generation failed: {e}")
        import traceback
        traceback.print_exc()
        return None


# -----------------------------
# Main Agent Logic
# -----------------------------

def run_business_plan_agent(research_data: Dict[str, Any], market_data: Dict[str, Any],
                            feasibility_data: Dict[str, Any], stakeholder_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Generate comprehensive business plan and export beautiful PDF pitch deck.
    Automatically switches to demo if API key is missing.
    """
    client = initialize_perplexity()
    if client:
        try:
            gemini_result = generate_business_plan_with_perplexity(
                {
                    "research_agent": research_data,
                    "market_agent": market_data,
                    "feasibility_agent": feasibility_data,
                    "stakeholder_agent": stakeholder_data,
                },
                client
            )
            slides = gemini_result.get("slides", [])
            # Generate beautiful PDF from all data
            pdf_path = generate_pdf_from_data(research_data, market_data, feasibility_data, stakeholder_data)
            return {
                "output": gemini_result,
                "pdf_path": pdf_path,
                "voice_message": "📊 Business Plan successfully generated with beautiful pitch deck PDF.",
            }
        except Exception as e:
            print(f"AI generation failed: {e}")

    # --- Fallback Mode ---
    slides = create_pitch_deck_slides(research_data, market_data, feasibility_data, stakeholder_data)
    # Generate beautiful PDF from all data
    pdf_path = generate_pdf_from_data(research_data, market_data, feasibility_data, stakeholder_data)
    return {
        "output": {
            "slides": slides,
            "executive_summary": "Demo mode: AI unavailable. Using fallback structured output with beautiful pitch deck.",
        },
        "pdf_path": pdf_path,
        "voice_message": "📋 Generated beautiful pitch deck with professional styling and exported to PDF.",
    }
