# Ola Ride Insights
Analyze bookings, cancellations, revenue and ratings using the supplied July dataset. No machine learning or Flask is required.

## Run on Windows / VS Code
Open this folder in VS Code and run:
```python.exe -m pip install -r requirements.txt
   python.exe -m notebook
```
Open Ola_Analysis.ipynb and run all cells. The cleaned CSV is already included. Reading the original Excel file may take several minutes. The notebook uses SQLite (built into Python) for the ten SQL questions; queries.sql can also be used in MySQL after importing the cleaned CSV as a table named rides.

Run the required Streamlit application:
```python.exe -m streamlit run app.py
```
Select a SQL question and optionally filter by vehicle, status or booking/customer ID. See PowerBI_Guide.md to create the required report and embed it.

## Deployment
Create a GitHub repository and upload the project files (exclude .venv). Only publish the dataset if you have permission. For a private dataset, keep the repository and app private. On Streamlit Community Cloud, select the repository, main branch and app.py. Choose Python 3.12 if available. The app reads ola_cleaned.csv directly; no remote SQL server is needed. Publish the Power BI report separately and enter its embed URL in the app. A private report may require authentication and appropriate permissions.

## Findings
103,024 bookings; 63,967 marked Success; 10,499 customer cancellations; 18,434 driver cancellations; 10,124 driver-not-found bookings. Successful booking value is ₹35,080,467. 3,926 records have Incomplete_Rides = Yes, despite being marked Success in the status field; the two source fields are preserved separately. Investigate that inconsistency before interpreting successful booking value as realized revenue. See SQL_results.txt for all ten answers. Average distance includes recorded zeros, as the SQL question does not restrict status. The data does not establish fraud or surge pricing effects.

Power BI Desktop report creation and cloud deployment require your Windows installation/account; they have not been performed here. The SQL queries were executed against the supplied data. The notebook and Streamlit UI have not been run end-to-end here.
