There is an Apache-style access log at /app/access.log. Parse it and write a
summary report as a JSON object to /app/report.json (absolute path).

The JSON object must have exactly these three keys:

1. "total_requests" — an integer: the total number of log lines (requests) in the file.
2. "unique_ips" — an integer: the number of distinct client IP addresses that appear in the file.
3. "top_path" — a string: the request path (e.g. "/index.html") that appears most often across all requests.

Success criteria:

1. /app/report.json exists and contains valid JSON.
2. "total_requests" equals the true number of requests in /app/access.log.
3. "unique_ips" equals the true number of distinct client IPs in /app/access.log.
4. "top_path" equals the single most frequently requested path in /app/access.log.