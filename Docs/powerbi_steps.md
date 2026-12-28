# Optional: rebuild the dashboard in Power BI
1. Get data > Text/CSV > data/logins_clean.csv
2. Card: count of rows. Second card: same, filtered to status = failed
3. Line chart: login_time (day) by count, filtered to failed
4. Stacked column: login_time (hour) by count, legend = status
5. Bar charts: username and ip_address by count, filtered to failed
6. Add slicers for date and username, then save as login_dashboard.pbix
