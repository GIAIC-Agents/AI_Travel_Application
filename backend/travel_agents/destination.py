import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# 🔑 Configure GROQ AI
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_destinations(destination, interests):
    """Generates recommended travel destinations using GROQ AI."""
    
    try:
        prompt = f"""Suggest 5 amazing places to visit in {destination} for someone interested in {interests}. 
        Please provide only the names of the places, each on a new line, without numbering or extra text."""
        
        response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=200,
            temperature=0.7
        )
        
        if response and response.choices:
            content = response.choices[0].message.content.strip()
            # Split by lines and clean up
            places = [line.strip() for line in content.split('\n') if line.strip()]
            return places[:5]  # Get top 5 suggestions
        
        return ["No suggestions found."]
        
    except Exception as e:
        print(f"Error in get_destinations: {e}")
        return ["Error generating suggestions. Please try again."]
