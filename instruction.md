An Apache-style access log is available at:

/app/access.log

Write a program that analyzes the log and writes a JSON report to:

/app/report.json

The JSON report must contain exactly these fields:

{
  "total_requests": <integer>,
  "unique_ips": <integer>,
  "top_path": "<string>"
}

Success criteria:

1. Read /app/access.log.
2. Count the total number of requests.
3. Count the number of unique client IP addresses.
4. Find the most frequently requested path.
5. Write the JSON report to /app/report.json
