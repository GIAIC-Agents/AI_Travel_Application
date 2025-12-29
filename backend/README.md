# AI Travel Planner Backend

FastAPI backend for AI-powered travel planning with GROQ integration.

## Features

- **AI-Powered Recommendations**: Uses GROQ (Llama 3.1) for destination suggestions
- **Smart Itinerary Generation**: Creates detailed day-by-day travel plans
- **Budget Calculation**: Estimates costs based on destination and duration
- **Currency Conversion**: Real-time currency conversion using Exchange Rate API
- **Report Generation**: PDF and Excel export functionality
- **RESTful API**: Clean FastAPI endpoints for frontend integration

## API Endpoints

### Main Endpoints

- `POST /plan-trip` - Generate complete travel plan
- `POST /generate-pdf` - Create PDF report
- `POST /generate-excel` - Create Excel report
- `GET /currencies` - Get supported currencies
- `GET /health` - Health check endpoint

### API Documentation
Visit `http://localhost:8000/docs` for interactive API documentation.

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Environment Variables
Make sure your `.env` file contains:
```
EXCHANGE_API_KEY=your_exchange_api_key
SERP_API_KEY=your_serp_api_key
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.1-8b-instant
```

### 3. Run the Server
```bash
# Using the startup script (Windows)
start.bat

# Or manually:
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

## Frontend Integration

### Example Request
```javascript
const response = await fetch('http://localhost:8000/plan-trip', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    destination: "Paris",
    country: "France",
    days: 5,
    budget: 2000,
    currency: "USD",
    interests: "Museums, Food, Architecture"
  })
});

const data = await response.json();
```

### Response Format
```json
{
  "destinations": ["Eiffel Tower", "Louvre Museum", "Notre-Dame", "Arc de Triomphe", "Champs-Élysées"],
  "itinerary": {
    "Day 1": "Visit Eiffel Tower and Seine River cruise...",
    "Day 2": "Explore Louvre Museum and nearby cafes..."
  },
  "total_cost": 1500.0,
  "converted_cost": 1500.0,
  "expense_breakdown": {
    "Accommodation": 600.0,
    "Food": 450.0,
    "Transport": 300.0,
    "Activities": 150.0
  },
  "travel_cost_info": ["Average daily cost in Paris: $150-200", "Best time to visit: April-June"],
  "currency": "USD"
}
```

## Project Structure

```
backend/
├── app.py              # Main FastAPI application
├── requirements.txt    # Python dependencies
├── .env               # Environment variables
├── start.bat          # Windows startup script
├── agents/            # AI agent modules
│   ├── destination.py # Destination recommendations
│   ├── itinerary.py   # Itinerary generation
│   └── budget.py      # Budget calculations
└── utils/             # Utility functions
    ├── pdf_gen.py     # PDF generation
    └── excel_export.py # Excel export
```

## API Keys Required

1. **GROQ API Key**: For AI model access
2. **Exchange Rate API**: For currency conversion
3. **SerpAPI**: For travel cost information

## Development

### Adding New Features
1. Create new agent in `agents/` directory
2. Add corresponding endpoint in `app.py`
3. Update Pydantic models if needed

### Testing
```bash
# Test the API
curl -X POST "http://localhost:8000/plan-trip" \
-H "Content-Type: application/json" \
-d '{
  "destination": "Tokyo",
  "country": "Japan",
  "days": 3,
  "budget": 1500,
  "currency": "USD",
  "interests": "Technology, Food, Culture"
}'
```

## Deployment

### Docker (Optional)
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Environment Variables in Production
Set environment variables in your hosting platform or use a secure `.env` file.

## Troubleshooting

### Common Issues
1. **API Key Errors**: Verify all API keys in `.env` are correct
2. **Import Errors**: Run `pip install -r requirements.txt`
3. **CORS Issues**: Update CORS origins in `app.py` for your frontend domain
4. **GROQ Model Issues**: Check model availability and API limits

### Logs
Check console output for detailed error messages and API response status.

## License

MIT License - feel free to use this for your projects!
