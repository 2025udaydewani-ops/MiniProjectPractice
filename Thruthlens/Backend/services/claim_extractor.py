# Backend/app/services/claim_extractor.py
import spacy

# Load the small English model we just downloaded
nlp = spacy.load("en_core_web_sm")

def extract_search_query(text: str):
    """
    Extracts the most important keywords (Entities and Noun Chunks) 
    to form a search query for Google.
    """
    doc = nlp(text)
    
    # 1. Look for Named Entities (People, Orgs, Countries) - These are best
    entities = [ent.text for ent in doc.ents]
    
    # 2. Look for Noun Chunks (Key phrases) as backup
    noun_chunks = [chunk.text for chunk in doc.noun_chunks if not chunk.root.is_stop]

    # LOGIC: If we find entities, use them. If not, use the noun chunks.
    if entities:
        # Join the top 3 entities to make a query
        query = " ".join(entities[:3])
    elif noun_chunks:
        # Fallback to top 3 noun phrases
        query = " ".join(noun_chunks[:3])
    else:
        query = text
    return query

print(extract_search_query("Donald trumph is the prime minister of India"))