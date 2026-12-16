| Test # | Input | Expected | Actual | Pass/Fail | Notes |
|---|---|---|---|---|---|
| 1 | CLM0001 | Complete, no flags, "No documents missing" | | | All documents present |
| 2 | CLM0041 | Incomplete, missing documents listed | | | |
| 3 | CLM0066 | Flag "filed before incident" | | | |
| 4 | CLM0070 | Incomplete, missing field "description" | | | AI summary button disabled |
| 5 | Empty file | Error, app stops | | | |
| 6 | CSV without "documents" column | Error naming the column | | | |
| 7 | CLM0082 | Flag "future date" | | | |
| 8 | CLM0083 | Flag "amount <= 0" | | | |
| 9 | CLM0084 (Travel) | Incomplete, "unknown policy_type" | | | |
| 10 | Two rows with the same claim_id | Both flagged duplicate | | | Edit a copy of the CSV |
| 11 | CLM0078 | Name, policy and phone redacted | | | |
| 12 | CLM0074 | 2-line summary and neutral question(s) | | | No fraud wording |
| 13 | Request for CLM0041 | All missing documents listed, download offered | | | |
| 14 | No API key | Table works, AI buttons disabled | | | |
