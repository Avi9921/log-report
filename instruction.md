There is an Apache-style access log at /app/access.log.

Analyze the log and write a JSON report to /app/report.json.

Success criteria:

1. Count the total number of requests and store it as "total_requests".

2. Count the number of unique client IP addresses and store it as "unique_ips".

3. Determine the most frequently requested request path and store it as "top_path".

4. Write valid JSON to /app/report.json containing exactly these three fields:
   - total_requests
   - unique_ips
   - top_path
