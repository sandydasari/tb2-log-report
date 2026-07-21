There is an Apache style access log at /app/access.log. Each line records one
request and looks like the following sample:

    192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024

The first field of each line is the client IP address, and the quoted section
holds the HTTP method followed by the request path.

Parse the log and write a summary report to /app/report.json. The report must be
a single JSON object with exactly three keys: "total_requests", "unique_ips",
and "top_path". One path is requested more often than any other, so there is no
tie to break.

Success criteria:

1. /app/report.json exists, is valid JSON, and contains a single JSON object
   with exactly the keys "total_requests", "unique_ips", and "top_path", and no
   extra keys.
2. "total_requests" is an integer equal to the number of lines in
   /app/access.log that are not empty.
3. "unique_ips" is an integer equal to the number of distinct client IP
   addresses appearing as the first field of the log lines.
4. "top_path" is the request path that occurs most often across all request
   lines in the log.
