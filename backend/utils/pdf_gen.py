from fpdf import FPDF
import os

def generate_pdf(destination, itinerary, expenses, total_cost, currency):
    """Generates a PDF report for the travel plan."""
    try:
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        
        # Title
        pdf.cell(200, 10, f"Travel Report for {destination}", ln=True, align='C')
        pdf.ln(10)
        
        # Itinerary
        pdf.cell(200, 10, "Travel Itinerary:", ln=True)
        pdf.set_font("Arial", size=10)
        for day, plan in itinerary.items():
            pdf.cell(200, 8, f"{day}: {plan}", ln=True)
        
        pdf.ln(10)
        pdf.set_font("Arial", size=12)
        
        # Expenses
        pdf.cell(200, 10, "Expenses Breakdown:", ln=True)
        pdf.set_font("Arial", size=10)
        for item, cost in expenses.items():
            pdf.cell(200, 8, f"{item}: ${cost}", ln=True)
        
        pdf.ln(5)
        pdf.set_font("Arial", size=12)
        pdf.cell(200, 10, f"Total Cost: {total_cost} {currency}", ln=True)
        
        # Save file
        file_name = f"{destination.replace(' ', '_')}_travel_report.pdf"
        file_path = os.path.join("reports", file_name)
        
        # Create reports directory if it doesn't exist
        os.makedirs("reports", exist_ok=True)
        
        pdf.output(file_path)
        return file_path
        
    except Exception as e:
        print(f"PDF generation error: {e}")
        return None
