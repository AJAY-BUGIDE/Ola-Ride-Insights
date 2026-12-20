# Power BI dashboard — five pages
Open Power BI Desktop → Get data → Text/CSV → ola_cleaned.csv → Load. Rename the table to rides. Set Date to Date, Booking_Value and Ride_Distance to numeric, ratings to decimal. Use the supplied Ola-Slides.pptx as the layout reference (five pages, black navigation and OLA branding). Create pages Overall, Vehicle Type, Revenue, Cancellation, Ratings. Add a date slicer and vehicle slicer on each page.

## Basic measures (Modeling → New measure)
```DAX
Total Bookings = COUNTROWS(rides)
Total Booking Value = SUM(rides[Booking_Value])
Success Booking Value = CALCULATE(SUM(rides[Booking_Value]), rides[Booking_Status] = "Success")
Average Distance = AVERAGE(rides[Ride_Distance])
Total Distance = SUM(rides[Ride_Distance])
Average Customer Rating = AVERAGE(rides[Customer_Rating])
Average Driver Rating = AVERAGE(rides[Driver_Ratings])
```

## Overall
- Line chart: Date on X, Total Bookings on Y (use Date, not hierarchy).
- Donut: Booking_Status as legend, Total Bookings as values.
- Cards: Total Bookings and Success Booking Value.

## Vehicle Type
- Bar chart: Vehicle_Type on Y, Total Distance on X; visual filter Top N = 5 by Total Distance, Apply filter.
- Table (as on slide 2): Vehicle_Type, Total Booking Value, Success Booking Value, Average Distance, Total Distance.

## Revenue
- Column chart: Payment_Method on X, Success Booking Value on Y; exclude blank payment method.
- Bar chart: Customer_ID on Y, Total Booking Value on X; Top N = 5 by Total Booking Value.
- Stacked column chart: Date on X, Ride_Distance on Y (count), distance bands as legend. Create bands by right-clicking Ride_Distance → New group → Bin size 10. This shows distance distribution per day rather than just daily total distance.

## Cancellation
- Bar chart: Canceled_Rides_by_Customer on Y, Total Bookings on X; filter Booking_Status to Canceled by Customer and exclude blank reasons.
- Bar chart: Canceled_Rides_by_Driver on Y, Total Bookings on X; filter Booking_Status to Canceled by Driver and exclude blank reasons.

## Ratings
- Bar chart: Vehicle_Type and Average Customer Rating.
- Column chart: Driver_Ratings on X, Total Bookings on Y; exclude blank ratings.
- Scatter chart: Average Customer Rating on X, Average Driver Rating on Y, Vehicle_Type in Values/Details (one point per vehicle type).
- Tables: Vehicle_Type and Average Driver Rating; Vehicle_Type and Average Customer Rating, matching slide 5.

Save as Ola_Ride_Insights.pbix. Use Home → Publish to publish to your workspace. In the Power BI service, open the report and use File → Embed report → Website or portal, then copy the embed URL into Streamlit. Authentication and licensing may be required. Do not use Publish to web unless the data is authorized for public disclosure.
