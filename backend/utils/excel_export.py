import pandas as pd
import os

def generate_excel(destination, itinerary, expenses, total_cost, currency):
    """Generates an Excel report with itinerary & expense breakdown."""
    try:
        # Create expense data
        excel_data = {
            "Category": list(expenses.keys()) + ["Total Cost"],
            "Cost": list(expenses.values()) + [total_cost]
        }
        
        df = pd.DataFrame(excel_data)
        
        # Create reports directory if it doesn't exist
        os.makedirs("reports", exist_ok=True)
        
        file_name = f"{destination.replace(' ', '_')}_travel_report.xlsx"
        file_path = os.path.join("reports", file_name)
        
        df.to_excel(file_path, index=False)
        
        print(f"✅ Excel report generated: {file_path}")
        return file_path
        
    except Exception as e:
        print(f"Excel generation error: {e}")
        return None

# ✅ Test Run
if __name__ == "__main__":
    sample_itinerary = {"Day 1": "Explore city", "Day 2": "Visit famous places"}
    sample_expenses = {"Hotel": 500, "Food": 200, "Transport": 100}
    
    generate_excel("Paris", sample_itinerary, sample_expenses, 800, "USD")
