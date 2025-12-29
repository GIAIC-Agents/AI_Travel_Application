import streamlit as st
from agents.destination import get_destinations
from agents.itinerary import create_itinerary
from agents.budget import calculate_budget, convert_currency, search_travel_costs
from utils.pdf_gen import generate_pdf
from utils.excel_export import generate_excel

st.set_page_config(page_title="🌍 AI Travel Planner", layout="wide")

st.title("🚀 AI-Powered Travel Planner")
st.write("Plan your perfect trip with AI-powered recommendations!")

# User Inputs
destination = st.text_input("Where do you want to go?", placeholder="Example: Paris, Dubai, Tokyo")
country = st.text_input("Select your country", placeholder="Example: USA, UK, Pakistan")
days = st.number_input("Enter number of days", min_value=1, max_value=30, step=1)
budget = st.number_input("Enter your budget ($)", min_value=100, max_value=20000, step=100)
currency = st.selectbox("Select your currency", ["USD", "EUR", "GBP", "PKR", "INR"])
interests = st.text_area("What are your interests?", placeholder="Example: Beaches, Museums, Adventure")

if st.button("Plan My Trip"):
    if not destination or not country or not interests:
        st.warning("⚠️ Please enter all required details!")
    else:
        st.success("Your AI travel plan is being generated... 🚀")

        # AI Agents Processing
        places = get_destinations(destination, interests)
        itinerary = create_itinerary(destination, interests, days)
        total_cost, expense_breakdown = calculate_budget(destination, country, days)
        converted_cost = convert_currency(total_cost, "USD", currency)
        travel_cost_info = search_travel_costs(destination)

        # Display Results
        st.subheader("🏝️ Recommended Destinations:")
        for place in places:
            st.write(f"- {place}")

        st.subheader("📅 AI-Generated Itinerary:")
        for day, plan in itinerary.items():
            st.write(f"**{day}:** {plan}")

        st.subheader("💰 Budget Breakdown:")
        for item, cost in expense_breakdown.items():
            st.write(f"{item}: ${cost}")

        st.write(f"**Total Cost (USD):** ${total_cost}")
        st.write(f"**Total Cost ({currency}):** {converted_cost:.2f} {currency}")

        st.subheader("✈️ Travel Cost Estimations:")
        for info in travel_cost_info:
            st.write(f"- {info}")

        # Download Options
        if st.button("Download PDF Report"):
            generate_pdf(destination, itinerary, expense_breakdown, converted_cost, currency)
            st.success("✅ PDF Report Downloaded!")

        if st.button("Download Excel Report"):
            generate_excel(destination, itinerary, expense_breakdown, converted_cost, currency)
            st.success("✅ Excel Report Downloaded!")
