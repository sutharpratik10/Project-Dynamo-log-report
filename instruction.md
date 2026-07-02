There is an access log at `/app/access.log`. Analyze the traffic and summarize what you find. Save your findings to `/app/report.json` so they can be reviewed.

Your `/app/report.json` must be a JSON object containing the following keys:
1. `total_requests`: The total number of requests in the log.
2. `unique_ips`: The number of unique client IP addresses.
3. `top_path`: The most popular path (the path with the most requests).
