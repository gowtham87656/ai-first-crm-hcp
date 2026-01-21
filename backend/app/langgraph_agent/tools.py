import os
import json
import re
from langchain_groq import ChatGroq

# -------------------------------
# LLM CONFIG
# -------------------------------
llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile",
    temperature=0
)

# -------------------------------
# UTILITY: CLEAN & PARSE JSON
# -------------------------------
def extract_json(text: str):
    cleaned = text.replace("```json", "").replace("```", "").strip()

    match = re.search(r"\{.*\}", cleaned, re.DOTALL)
    if not match:
        return None, cleaned

    json_text = match.group()

    # Try strict JSON first
    try:
        return json.loads(json_text), None
    except:
        pass

    # Fix Python-style dict (single quotes)
    try:
        fixed = json_text.replace("'", '"')
        return json.loads(fixed), None
    except:
        return None, json_text

# -------------------------------
# TOOL 1: Log Interaction
# -------------------------------
def log_interaction_tool(user_text: str):
    prompt = f"""
You are an AI assistant for a pharmaceutical CRM.

Extract the following fields strictly as JSON:
- doctor_name
- medicine_name
- sentiment (Positive / Neutral / Negative)
- summary

Rules:
- Return ONLY JSON
- No markdown
- No explanation

Text:
{user_text}
"""

    response = llm.invoke(prompt)
    data, error = extract_json(response.content)

    if data:
        return data

    return {
        "error": "Log interaction JSON parsing failed",
        "raw": error
    }


# -------------------------------
# TOOL 2: Edit Interaction
# -------------------------------
def edit_interaction_tool(original_data: dict, edit_request: str):
    prompt = f"""
You are editing an existing CRM interaction record.

Original interaction:
{original_data}

User request:
{edit_request}

Rules:
- Update only requested fields
- Keep other fields unchanged
- Return ONLY updated JSON
"""

    response = llm.invoke(prompt)
    data, error = extract_json(response.content)

    if data:
        return data

    return {
        "error": "Edit interaction JSON parsing failed",
        "raw": error
    }


# -------------------------------
# TOOL 3: Fetch HCP History
# -------------------------------
def fetch_hcp_history_tool(hcp_name: str):
    # Mocked history (acceptable for assignment)
    return {
        "hcp_name": hcp_name,
        "previous_interactions": [
            {
                "product": "Paracetamol",
                "sentiment": "Neutral",
                "date": "2025-12-10"
            },
            {
                "product": "Amoxicillin",
                "sentiment": "Positive",
                "date": "2026-01-15"
            }
        ]
    }


# -------------------------------
# TOOL 4: Sentiment Analysis
# -------------------------------
def sentiment_analysis_tool(text: str):
    prompt = f"""
Classify sentiment of the interaction.
Return ONLY one word: Positive, Neutral, or Negative.

Text:
{text}
"""
    response = llm.invoke(prompt)
    return {
        "sentiment": response.content.strip()
    }


# -------------------------------
# TOOL 5: Follow-up Recommendation
# -------------------------------
def followup_recommendation_tool(interaction_summary: str):
    prompt = f"""
You are a sales assistant.

Based on the interaction summary below, suggest the next best action.
Keep it short and practical.

Interaction summary:
{interaction_summary}
"""
    response = llm.invoke(prompt)
    return {
        "recommendation": response.content.strip()
    }
