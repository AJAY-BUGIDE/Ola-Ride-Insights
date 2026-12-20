import streamlit as st
import pandas as pd
import sqlite3
import streamlit.components.v1 as components

st.title('Ola Ride Insights')
df = pd.read_csv('ola_cleaned.csv')
vehicle = st.sidebar.selectbox('Vehicle type', ['All'] + sorted(df.Vehicle_Type.dropna().unique()))
status = st.sidebar.selectbox('Booking status', ['All'] + sorted(df.Booking_Status.dropna().unique()))
search = st.sidebar.text_input('Search booking or customer ID')
if vehicle != 'All':
    df = df[df.Vehicle_Type == vehicle]
if status != 'All':
    df = df[df.Booking_Status == status]
if search:
    df = df[df.Booking_ID.str.contains(search, case=False, regex=False, na=False) | df.Customer_ID.str.contains(search, case=False, regex=False, na=False)]
st.metric('Bookings', len(df))
st.metric('Successful booking value', f"₹{df.loc[df.Booking_Status == 'Success', 'Booking_Value'].sum():,.0f}")
queries = {'Retrieve all successful bookings': "SELECT * FROM rides WHERE Booking_Status = 'Success'", 'Average ride distance for each vehicle type': 'SELECT Vehicle_Type, ROUND(AVG(Ride_Distance),2) AS Avg_Distance FROM rides GROUP BY Vehicle_Type', 'Total rides cancelled by customers': "SELECT COUNT(*) AS Customer_Cancellations FROM rides WHERE Booking_Status = 'Canceled by Customer'", 'Top 5 customers by number of rides': 'SELECT Customer_ID, COUNT(*) AS Total_Rides FROM rides GROUP BY Customer_ID ORDER BY Total_Rides DESC, Customer_ID LIMIT 5', 'Driver cancellations due to personal and car-related issues': "SELECT COUNT(*) AS Driver_Cancellations FROM rides WHERE Booking_Status = 'Canceled by Driver' AND Canceled_Rides_by_Driver = 'Personal & Car related issue'", 'Maximum and minimum driver ratings for Prime Sedan': "SELECT MAX(Driver_Ratings) AS Max_Rating, MIN(Driver_Ratings) AS Min_Rating FROM rides WHERE Vehicle_Type = 'Prime Sedan'", 'All UPI rides': "SELECT * FROM rides WHERE Payment_Method = 'UPI'", 'Average customer rating per vehicle type': 'SELECT Vehicle_Type, ROUND(AVG(Customer_Rating),2) AS Avg_Rating FROM rides GROUP BY Vehicle_Type', 'Total successful booking value': "SELECT SUM(Booking_Value) AS Total_Revenue FROM rides WHERE Booking_Status = 'Success'", 'Incomplete rides and reasons': "SELECT Booking_ID, Incomplete_Rides_Reason FROM rides WHERE Incomplete_Rides = 'Yes'"}
question = st.selectbox('SQL question', list(queries))
with sqlite3.connect(':memory:') as conn:
    df.to_sql('rides', conn, index=False, if_exists='replace')
    result = pd.read_sql_query(queries[question], conn)
st.code(queries[question], language='sql')
st.dataframe(result)
st.caption(f'{len(result):,} result rows; filters apply to SQL results.')
st.subheader('Power BI report')
url = st.text_input('Power BI embed URL')
if url.startswith('https://app.powerbi.com/'):
    components.iframe(url, height=650, scrolling=True)
else:
    st.info('Publish your Power BI report and enter its embed URL. Private reports may require sign-in.')
