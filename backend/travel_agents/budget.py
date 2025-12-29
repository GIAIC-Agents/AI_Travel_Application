import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# 🔑 API KEYS
EXCHANGE_API_KEY = os.getenv("EXCHANGE_API_KEY")
SERP_API_KEY = os.getenv("SERP_API_KEY")

EXCHANGE_API_URL = "https://v6.exchangerate-api.com/v6"

def convert_currency(amount, from_currency, to_currency):
    """Convert currency using Exchange Rate API."""
    try:
        url = f"{EXCHANGE_API_URL}/{EXCHANGE_API_KEY}/latest/{from_currency}"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        if "conversion_rates" in data:
            return round(amount * data["conversion_rates"].get(to_currency, 1), 2)
        else:
            raise ValueError("Invalid response from exchange API")
            
    except Exception as e:
        print(f"Currency conversion error: {e}")
        return amount  # Return original amount if conversion fails

def search_travel_costs(destination):
    """Search for travel cost information using SERP API."""
    try:
        url = f"https://serpapi.com/search?engine=google&q={destination}+travel+cost+estimate&api_key={SERP_API_KEY}"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        if "organic_results" in data:
            return [result.get("title", "") for result in data["organic_results"][:3]]
        else:
            return ["No travel cost information available"]
            
    except Exception as e:
        print(f"Travel cost search error: {e}")
        return ["Error fetching travel cost information"]

def calculate_budget(destination, country, days):
    """Calculate estimated budget for the trip."""
    try:
        # Since the original API endpoint seems to be a placeholder, 
        # we'll create a reasonable estimation based on destination and days
        # In a real implementation, you'd use a proper travel cost API
        
        # Base daily costs by region (rough estimates)
        base_costs = {
            "usa": 150, "europe": 120, "asia": 80, "middle east": 100,
            "africa": 70, "south america": 60, "oceania": 140
        }
        
        # Determine region based on destination (simplified)
        destination_lower = destination.lower()
        if any(country in destination_lower for country in ["usa", "america", "canada"]):
            daily_cost = base_costs["usa"]
        elif any(country in destination_lower for country in ["france", "germany", "italy", "spain", "uk", "europe"]):
            daily_cost = base_costs["europe"]
        elif any(country in destination_lower for country in ["china", "japan", "india", "thailand", "asia"]):
            daily_cost = base_costs["asia"]
        elif any(country in destination_lower for country in ["dubai", "uae", "saudi", "middle east"]):
            daily_cost = base_costs["middle east"]
        else:
            daily_cost = 100  # Default
        
        # Calculate expenses
        accommodation = daily_cost * 0.4 * days
        food = daily_cost * 0.3 * days
        transport = daily_cost * 0.2 * days
        activities = daily_cost * 0.1 * days
        
        expenses = {
            "Accommodation": round(accommodation, 2),
            "Food": round(food, 2),
            "Transport": round(transport, 2),
            "Activities": round(activities, 2)
        }
        
        total_cost = sum(expenses.values())
        
        return total_cost, expenses
        
    except Exception as e:
        print(f"Budget calculation error: {e}")
        # Return fallback values
        fallback_expenses = {
            "Accommodation": days * 60,
            "Food": days * 40,
            "Transport": days * 30,
            "Activities": days * 20
        }
        return sum(fallback_expenses.values()), fallback_expenses
