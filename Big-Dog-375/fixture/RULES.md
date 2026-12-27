# Rules for summary.json
- Count December 2026 only. Ignore exact duplicate rows. Apply corrections.txt.
- Only paid sales count. Store and status ignore case and stray spaces.
Write one JSON object:
- "revenue_by_store": North, South and East, as numbers with cents
- "total_revenue": number
- "units_by_item": units sold per item, only items that sold
- "best_day": the date with the most revenue, as YYYY-MM-DD
- "excluded_ids": sorted ids of rows left out because of status or date, after corrections
