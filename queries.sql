-- 1. Retrieve all successful bookings
SELECT * FROM rides WHERE Booking_Status = 'Success';

-- 2. Average ride distance for each vehicle type
SELECT Vehicle_Type, ROUND(AVG(Ride_Distance),2) AS Avg_Distance FROM rides GROUP BY Vehicle_Type;

-- 3. Total rides cancelled by customers
SELECT COUNT(*) AS Customer_Cancellations FROM rides WHERE Booking_Status = 'Canceled by Customer';

-- 4. Top 5 customers by number of rides
SELECT Customer_ID, COUNT(*) AS Total_Rides FROM rides GROUP BY Customer_ID ORDER BY Total_Rides DESC, Customer_ID LIMIT 5;

-- 5. Driver cancellations due to personal and car-related issues
SELECT COUNT(*) AS Driver_Cancellations FROM rides WHERE Booking_Status = 'Canceled by Driver' AND Canceled_Rides_by_Driver = 'Personal & Car related issue';

-- 6. Maximum and minimum driver ratings for Prime Sedan
SELECT MAX(Driver_Ratings) AS Max_Rating, MIN(Driver_Ratings) AS Min_Rating FROM rides WHERE Vehicle_Type = 'Prime Sedan';

-- 7. All UPI rides
SELECT * FROM rides WHERE Payment_Method = 'UPI';

-- 8. Average customer rating per vehicle type
SELECT Vehicle_Type, ROUND(AVG(Customer_Rating),2) AS Avg_Rating FROM rides GROUP BY Vehicle_Type;

-- 9. Total successful booking value
SELECT SUM(Booking_Value) AS Total_Revenue FROM rides WHERE Booking_Status = 'Success';

-- 10. Incomplete rides and reasons
SELECT Booking_ID, Incomplete_Rides_Reason FROM rides WHERE Incomplete_Rides = 'Yes';