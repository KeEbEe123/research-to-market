# Perplexity Search Integration - Real-Time Market Intelligence

## Overview
This document describes the integration of Perplexity's web search capabilities to provide real-time market intelligence and business analysis.

## What Changed

### 1. **Enabled Perplexity's Search Engine**
- **Model**: Changed from `sonar-pro` to `sonar` (search-enabled model)
- **Search Parameters**: 
  - `search_domain_filter`: None (searches all domains)
  - `search_recency_filter`: "month" (prioritizes recent data)
- **Citations**: Logs number of sources retrieved for transparency

### 2. **Enhanced Market Analysis with Real-Time Data**
The `analyze_market_with_perplexity()` function now:
- **Searches the web** for current market data
- Retrieves **real competitor names** from actual companies
- Gets **current market trends** based on recent articles and reports
- Provides **specific TAM/SAM/SOM estimates** with currency and timeframes
- Includes **growth rate analysis** from real market research

**Example Output**:
```json
{
  "TAM": "$85B (2024)",
  "SAM": "$12B",
  "SOM": "$600M",
  "competitors": ["Anthropic", "OpenAI", "Cohere", "Hugging Face"],
  "trends": [
    "Enterprise AI adoption accelerating",
    "Shift to domain-specific AI models",
    "Focus on AI safety and governance"
  ],
  "growth_rate": "35% CAGR"
}
```

### 3. **Real-Time Feasibility Assessment**
The `assess_feasibility_with_perplexity()` function now:
- **Searches for similar startups** and their outcomes
- Retrieves **current funding information** and trends
- Identifies **real challenges** faced by comparable companies
- Provides **data-driven timelines** based on industry benchmarks
- Lists **actual similar startups** for comparison

**Example Output**:
```json
{
  "similar_startups": ["Runway ML", "Stability AI", "Midjourney"],
  "feasibility_score": 8,
  "resources": {
    "time": "18-24 months",
    "team_size": "15-20 people",
    "budget": "$3M-$5M"
  },
  "success_factors": [
    "Strong technical team with ML expertise",
    "Enterprise partnerships",
    "Clear differentiation from competitors"
  ]
}
```

### 4. **Data-Driven Business Plan Generation**
The `generate_business_plan_with_perplexity()` function now:
- **Researches successful business models** in similar spaces
- Gets **current funding trends** from the market
- Identifies **real go-to-market strategies** that worked
- Provides **industry-standard revenue models**
- Suggests **viable exit strategies** based on recent M&A activity

## Benefits

### 1. **Accuracy**
- Real market data instead of generic estimates
- Current competitor landscape
- Up-to-date funding information

### 2. **Relevance**
- Recent market trends (last month prioritized)
- Current industry benchmarks
- Real company examples

### 3. **Transparency**
- Citation logging shows number of sources
- Search activity is logged for debugging
- Fallback data clearly marked

### 4. **Actionability**
- Specific company names for competitive analysis
- Real examples of similar ventures
- Data-driven resource estimates

## API Usage

### Setting Up Perplexity API Key
```bash
# Get your API key from: https://www.perplexity.ai/settings/api

# Set environment variable (PowerShell)
$env:PERPLEXITY_API_KEY="your-api-key-here"

# Or add to .env file
PERPLEXITY_API_KEY=your-api-key-here
```

### Testing the Integration
```bash
# Test basic connection
python test_gemini_connection.py

# Test full agent pipeline
python test_app.py

# Run the full application
streamlit run app.py
```

## How It Works

### Search-Enabled Analysis Flow
```
User Input (Research Paper)
    ↓
Research Agent (analyzes locally)
    ↓
Market Agent → 🔍 Perplexity searches web for:
               - Current market size data
               - Real competitor companies
               - Recent industry trends
    ↓
Feasibility Agent → 🔍 Perplexity searches web for:
                    - Similar startup outcomes
                    - Funding information
                    - Development timelines
    ↓
Business Plan Agent → 🔍 Perplexity searches web for:
                      - Successful business models
                      - Go-to-market strategies
                      - Exit opportunities
    ↓
Investor-Ready Pitch Deck
```

### Search Query Examples

**Market Analysis Query**:
```
"Search the web and analyze the current market for AI-powered medical diagnosis tools.
Provide TAM/SAM/SOM estimates, list actual competitor companies like Google Health, 
IBM Watson Health, and identify current trends in healthcare AI adoption."
```

**Feasibility Query**:
```
"Search for similar AI healthcare startups. What challenges did companies like 
Babylon Health and Ada Health face? What are current funding trends in digital 
health? Provide realistic development timelines based on industry benchmarks."
```

## Logging and Debugging

The system now provides comprehensive logging:
- `🔍 Web search enabled for real-time data` - Search is active
- `📚 Retrieved X citations` - Number of sources used
- `✅ Successfully parsed JSON response` - Data extracted successfully
- `⚠️ Using fallback data` - When search fails, fallback is used

## Best Practices

1. **Always provide context** in prompts to guide search effectively
2. **Request specific data types** (company names, numbers, dates)
3. **Enable search recency** for time-sensitive market data
4. **Check logs** to verify search is being used
5. **Have fallback data** for when API is unavailable

## Limitations

- Perplexity API rate limits apply
- Search quality depends on prompt specificity
- Some markets may have limited online data
- Demo mode still available when API key not set

## Cost Considerations

- **Sonar model**: ~$1 per 1M tokens (with search)
- **Typical analysis**: 3-5 searches per research paper
- **Estimated cost**: $0.01-0.05 per complete analysis

Much cheaper than hiring analysts while providing real-time data!

## Future Enhancements

- [ ] Cache search results to reduce API calls
- [ ] Add domain-specific search filters
- [ ] Extract and display citations in UI
- [ ] Allow users to specify search recency
- [ ] Add support for other Perplexity models (sonar-reasoning)
- [ ] Implement search result validation

## Troubleshooting

**Issue**: Getting fallback data instead of real search results
- **Check**: Is PERPLEXITY_API_KEY set correctly?
- **Check**: Look for "🔍 Web search enabled" in logs
- **Check**: Verify API key at https://www.perplexity.ai/settings/api

**Issue**: JSON parsing errors
- **Check**: Response text in logs
- **Solution**: Improve prompt to request valid JSON only
- **Fallback**: System will use fallback data automatically

**Issue**: Slow responses
- **Reason**: Web search takes time to retrieve multiple sources
- **Normal**: 3-10 seconds per search-enabled query
- **Solution**: Patience! Real-time data is worth the wait

## Summary

The integration now leverages Perplexity's **real-time web search** to provide:
- ✅ **Real market data** (not estimates)
- ✅ **Actual competitor names** (not placeholders)  
- ✅ **Current trends** (from recent sources)
- ✅ **Data-driven assessments** (from similar companies)
- ✅ **Industry benchmarks** (from real examples)

This transforms the system from a **generic analysis tool** to a **real-time market intelligence platform**!