# Backend/app/services/fact_checker.py
import os
import requests
from dotenv import load_dotenv
import claim_extractor

# Load the API Key from your .env file
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

def check_google_facts(query: str):
    """
    Queries Google Fact Check Tools API with the extracted keywords.
    """
    if not API_KEY:
        return {"error": "API Key not found. Check your .env file."}

    url = "https://factchecktools.googleapis.com/v1alpha1/claims:search"
    
    params = {
        "query": query,
        "key": API_KEY,
        "languageCode": "en-US"
    }

    response = requests.get(url, params=params)
    
    if response.status_code == 200:
        data = response.json()
        # If claims are found, return the top one
        if "claims" in data:
            return data
        else:
            return [] # No fact checks found for this topic
    else:
        return {"error": f"Google API Error: {response.status_code}"}

query = claim_extractor.extract_search_query("Donald trumph is the Prime Minister of India")
print(query)
print(check_google_facts(query))