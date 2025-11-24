import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

# --- Configuration & Data ---
st.set_page_config(page_title="SkyBooker - HYD to GOI", layout="wide")

def get_flight_data():
    """Returns mock flight data for HYD -> GOI and GOI -> HYD."""
    
    # Hyderabad to Goa Flights
    hyd_to_goi = [
        {"Airline": "IndiGo", "Flight": "6E-554", "Dep": "06:00", "Arr": "07:30", "Duration": "1h 30m", "Price": 4500},
        {"Airline": "Air India", "Flight": "AI-889", "Dep": "09:15", "Arr": "10:50", "Duration": "1h 35m", "Price": 5200},
        {"Airline": "SpiceJet", "Flight": "SG-102", "Dep": "14:00", "Arr": "15:30", "Duration": "1h 30m", "Price": 4800},
        {"Airline": "Vistara", "Flight": "UK-845", "Dep": "18:45", "Arr": "20:15", "Duration": "1h 30m", "Price": 6100},
        {"Airline": "IndiGo", "Flight": "6E-221", "Dep": "21:30", "Arr": "23:00", "Duration": "1h 30m", "Price": 4200},
    ]
    
    # Goa to Hyderabad Flights
    goi_to_hyd = [
        {"Airline": "IndiGo", "Flight": "6E-559", "Dep": "08:00", "Arr": "09:30", "Duration": "1h 30m", "Price": 4600},
        {"Airline": "Air India", "Flight": "AI-890", "Dep": "11:30", "Arr": "13:05", "Duration": "1h 35m", "Price": 5300},
        {"Airline": "SpiceJet", "Flight": "SG-105", "Dep": "16:00", "Arr": "17:30", "Duration": "1h 30m", "Price": 4900},
        {"Airline": "Vistara", "Flight": "UK-846", "Dep": "20:50", "Arr": "22:20", "Duration": "1h 30m", "Price": 6200},
        {"Airline": "IndiGo", "Flight": "6E-225", "Dep": "23:30", "Arr": "01:00", "Duration": "1h 30m", "Price": 4100},
    ]
    
    return pd.DataFrame(hyd_to_goi), pd.DataFrame(goi_to_hyd)

# --- Main Application ---
def main():
    st.title("✈️ SkyBooker: Hyderabad ⇄ Goa")
    st.markdown("Book your flights easily from Hyderabad (HYD) to Goa (GOI) and back.")
    
    # --- Date Selection ---
    st.subheader("📅 Select Travel Dates")
    col1, col2 = st.columns(2)
    with col1:
        dep_date = st.date_input("Departure Date", min_value=datetime.today())
    with col2:
        ret_date = st.date_input("Return Date", min_value=dep_date + timedelta(days=1))
        
    st.divider()
    
    # --- Flight Selection ---
    df_outbound, df_inbound = get_flight_data()
    
    col_out, col_in = st.columns(2)
    
    # Outbound Flights
    with col_out:
        st.subheader(f"🛫 Hyderabad → Goa ({dep_date})")
        
        # Create a selection mechanism using radio buttons with formatted labels
        # We create a list of strings to display in the radio button
        outbound_options = [
            f"{row['Airline']} ({row['Flight']}) | {row['Dep']} - {row['Arr']} | ₹{row['Price']}" 
            for index, row in df_outbound.iterrows()
        ]
        
        selected_outbound_str = st.radio("Select Outbound Flight:", outbound_options)
        
        # Find the selected row based on the string
        selected_outbound_idx = outbound_options.index(selected_outbound_str)
        selected_outbound = df_outbound.iloc[selected_outbound_idx]
        
        # Show details in a nice card-like way
        st.info(f"**Selected:** {selected_outbound['Airline']} {selected_outbound['Flight']}\n\n"
                f"Time: {selected_outbound['Dep']} - {selected_outbound['Arr']} ({selected_outbound['Duration']})\n\n"
                f"Price: ₹{selected_outbound['Price']}")

    # Inbound Flights
    with col_in:
        st.subheader(f"🛬 Goa → Hyderabad ({ret_date})")
        
        inbound_options = [
            f"{row['Airline']} ({row['Flight']}) | {row['Dep']} - {row['Arr']} | ₹{row['Price']}" 
            for index, row in df_inbound.iterrows()
        ]
        
        selected_inbound_str = st.radio("Select Return Flight:", inbound_options)
        
        selected_inbound_idx = inbound_options.index(selected_inbound_str)
        selected_inbound = df_inbound.iloc[selected_inbound_idx]
        
        st.info(f"**Selected:** {selected_inbound['Airline']} {selected_inbound['Flight']}\n\n"
                f"Time: {selected_inbound['Dep']} - {selected_inbound['Arr']} ({selected_inbound['Duration']})\n\n"
                f"Price: ₹{selected_inbound['Price']}")

    st.divider()
    
    # --- Booking Section ---
    st.subheader("🧾 Booking Summary")
    
    total_price = selected_outbound['Price'] + selected_inbound['Price']
    
    if st.button("Book Ticket", type="primary", use_container_width=True):
        st.success("🎉 Booking Confirmed! Your tickets have been booked successfully.")
        
        summary_col1, summary_col2 = st.columns(2)
        
        with summary_col1:
            st.markdown("### 🛫 Outbound")
            st.write(f"**Date:** {dep_date}")
            st.write(f"**Flight:** {selected_outbound['Airline']} ({selected_outbound['Flight']})")
            st.write(f"**Time:** {selected_outbound['Dep']} - {selected_outbound['Arr']}")
            st.write(f"**Price:** ₹{selected_outbound['Price']}")
            
        with summary_col2:
            st.markdown("### 🛬 Return")
            st.write(f"**Date:** {ret_date}")
            st.write(f"**Flight:** {selected_inbound['Airline']} ({selected_inbound['Flight']})")
            st.write(f"**Time:** {selected_inbound['Dep']} - {selected_inbound['Arr']}")
            st.write(f"**Price:** ₹{selected_inbound['Price']}")
            
        st.markdown("---")
        st.markdown(f"## **Total Amount Paid: ₹{total_price}**")
        st.balloons()

if __name__ == "__main__":
    main()
