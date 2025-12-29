import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# 🔑 Configure GROQ AI
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def create_itinerary(destination, interests, days):
    """Creates a detailed travel itinerary using GROQ AI."""
    
    try:
        prompt = f"""Create a detailed {days}-day travel itinerary for {destination} focusing on {interests}. 
        Please format the response with each day clearly labeled (Day 1, Day 2, etc.) followed by the plan for that day.
        Make it practical and engaging."""
        
        response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=1000,
            temperature=0.8
        )
        
        if response and response.choices:
            content = response.choices[0].message.content.strip()
            
            # Parse the response into a dictionary
            itinerary_dict = {}
            lines = content.split('\n')
            current_day = None
            
            for line in lines:
                line = line.strip()
                if line.lower().startswith('day') and ':' in line:
                    current_day = line.split(':')[0].strip()
                    itinerary_dict[current_day] = line.split(':', 1)[1].strip()
                elif current_day and line:
                    itinerary_dict[current_day] += " " + line
            
            return itinerary_dict if itinerary_dict else {"Itinerary": content}
        
        return {"Error": "Could not generate itinerary."}
        
    except Exception as e:
        print(f"Error in create_itinerary: {e}")
        return {"Error": f"Itinerary generation failed: {str(e)}"}
