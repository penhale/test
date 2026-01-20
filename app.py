import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Campsite Data Dashboard", layout="wide")

st.title("📊 Campsite Analytics Dashboard")
st.markdown("Upload your booking and payment files to refresh the insights.")

# Sidebar for file uploads
with st.sidebar:
    st.header("Upload Data")
    booking_file = st.file_uploader("Upload Bookings (tbfg)", type=['csv', 'xlsx'])
    payment_file = st.file_uploader("Upload Payments (tpfg)", type=['csv', 'xlsx'])

if booking_file and payment_file:
    # Load data
    bookings = pd.read_csv(booking_file) if booking_file.name.endswith('.csv') else pd.read_excel(booking_file)
    payments = pd.read_csv(payment_file) if payment_file.name.endswith('.csv') else pd.read_excel(payment_file)

    # Clean & Process
    bookings['Arrival Date'] = pd.to_datetime(bookings['Arrival Date'], errors='coerce')
    bookings['Year'] = bookings['Arrival Date'].dt.year
    bookings['Month'] = bookings['Arrival Date'].dt.strftime('%b')
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    # 1. Metric Highlights
    total_rev = payments['amount'].sum()
    total_book = len(bookings)
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Bookings", f"{total_book:,}")
    col2.metric("Total Revenue", f"£{total_rev:,.2f}")
    col3.metric("Avg. Stay", f"{bookings['Period'].mean():.1f} nights")

    # 2. Monthly Comparison Graph
    st.subheader("📅 Monthly Booking Comparison Across Years")
    pivot = bookings.groupby(['Year', 'Month']).size().unstack(fill_value=0)
    pivot = pivot.reindex(columns=[m for m in month_order if m in pivot.columns])
    
    fig, ax = plt.subplots(figsize=(12, 6))
    pivot.T.plot(kind='bar', ax=ax, width=0.8)
    plt.legend(title="Year", bbox_to_anchor=(1, 1))
    plt.xticks(rotation=0)
    st.pyplot(fig)

    # 3. Yearly Growth Stacked
    st.subheader("📈 Annual Growth (Stacked by Month)")
    fig2, ax2 = plt.subplots(figsize=(12, 6))
    pivot.plot(kind='bar', stacked=True, ax=ax2, colormap='viridis')
    st.pyplot(fig2)

else:
    st.info("Please upload both the Bookings and Payments files in the sidebar to begin.")