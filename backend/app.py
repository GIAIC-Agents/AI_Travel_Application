from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Optional
import os
from dotenv import load_dotenv

from travel_agents.destination import get_destinations
from travel_agents.itinerary import create_itinerary
from travel_agents.budget import calculate_budget, convert_currency, search_travel_costs
from utils.pdf_gen import generate_pdf
from utils.excel_export import generate_excel

# Load environment variables
load_dotenv()

app = FastAPI(title="AI Travel Planner API", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class TravelRequest(BaseModel):
    destination: str
    country: str
    days: int
    budget: float
    currency: str
    interests: str

class TravelResponse(BaseModel):
    destinations: List[str]
    itinerary: Dict[str, str]
    total_cost: float
    converted_cost: float
    expense_breakdown: Dict[str, float]
    travel_cost_info: List[str]
    currency: str

@app.get("/")
async def root():
    return {"message": "AI Travel Planner API is running!"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "AI Travel Planner"}

@app.post("/plan-trip", response_model=TravelResponse)
async def plan_trip(request: TravelRequest):
    try:
        print(f"Received request: {request}")
        
        # Validate input
        if not request.destination or not request.country or not request.interests:
            raise HTTPException(status_code=400, detail="All fields are required")
        
        if request.days < 1 or request.days > 30:
            raise HTTPException(status_code=400, detail="Days must be between 1 and 30")
        
        if request.budget < 100:
            raise HTTPException(status_code=400, detail="Budget must be at least $100")
        
        print("Starting AI Agents Processing...")
        
        # AI Agents Processing
        destinations = get_destinations(request.destination, request.interests)
        print(f"Destinations generated: {len(destinations)}")
        
        itinerary = create_itinerary(request.destination, request.interests, request.days)
        print(f"Itinerary generated with {len(itinerary)} days")
        
        total_cost, expense_breakdown = calculate_budget(request.destination, request.country, request.days)
        print(f"Budget calculated: ${total_cost}")
        
        converted_cost = convert_currency(total_cost, "USD", request.currency)
        print(f"Currency converted: ${converted_cost}")
        
        travel_cost_info = search_travel_costs(request.destination)
        print(f"Travel cost info retrieved: {len(travel_cost_info)} items")
        
        response = TravelResponse(
            destinations=destinations,
            itinerary=itinerary,
            total_cost=total_cost,
            converted_cost=converted_cost,
            expense_breakdown=expense_breakdown,
            travel_cost_info=travel_cost_info,
            currency=request.currency
        )
        
        print("Response created successfully")
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Unexpected error in plan_trip: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")

@app.post("/generate-pdf")
async def create_pdf_report(request: TravelRequest):
    try:
        # Generate the same data as in plan_trip
        destinations = get_destinations(request.destination, request.interests)
        itinerary = create_itinerary(request.destination, request.interests, request.days)
        total_cost, expense_breakdown = calculate_budget(request.destination, request.country, request.days)
        converted_cost = convert_currency(total_cost, "USD", request.currency)
        
        # Generate PDF
        pdf_path = generate_pdf(request.destination, itinerary, expense_breakdown, converted_cost, request.currency)
        
        return {"message": "PDF generated successfully", "file_path": pdf_path}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF generation failed: {str(e)}")

@app.post("/generate-excel")
async def create_excel_report(request: TravelRequest):
    try:
        # Generate the same data as in plan_trip
        destinations = get_destinations(request.destination, request.interests)
        itinerary = create_itinerary(request.destination, request.interests, request.days)
        total_cost, expense_breakdown = calculate_budget(request.destination, request.country, request.days)
        converted_cost = convert_currency(total_cost, "USD", request.currency)
        
        # Generate Excel
        excel_path = generate_excel(request.destination, itinerary, expense_breakdown, converted_cost, request.currency)
        
        return {"message": "Excel generated successfully", "file_path": excel_path}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Excel generation failed: {str(e)}")

@app.get("/currencies")
async def get_supported_currencies():
    return {
        "currencies": ["USD", "EUR", "GBP", "PKR", "INR", "JPY", "CAD", "AUD", "CHF", "CNY"]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
