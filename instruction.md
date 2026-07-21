Analyze the Apache-style access log in the working directory and write a compact JSON summary for review.

Write the final output to the absolute path `/app/report.json`. The file must be a JSON object with exactly these keys: `total_requests`, `unique_ips`, and `top_path`.

Success criteria:

1. `/app/report.json` exists when the task is finished.
2. `/app/report.json` is valid JSON and contains exactly the keys `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` is `6`.
4. `unique_ips` is `3`.
5. `top_path` is `/index.html`.
