import csv
import os
import random
from datetime import date, timedelta

random.seed(42)
DOCS = {
    "Motor": ["claim_form", "driving_license", "rc_copy", "repair_estimate", "damage_photos"],
    "Health": ["claim_form", "id_proof", "discharge_summary", "hospital_bill", "prescription"],
    "Home": ["claim_form", "id_proof", "ownership_proof", "damage_photos", "repair_estimate"],
}
TEXT = {
    "Motor": "My car was hit from behind and the rear bumper is damaged.",
    "Health": "I was admitted to hospital with a high fever and received treatment.",
    "Home": "A pipe burst in the kitchen and water damaged the cabinets.",
}
CONFLICT = [
    "The incident happened on 25 December 2025.",
    "This happened two months after I filed the claim.",
    "The damage occurred during the Diwali week in November 2026.",
    "It happened yesterday, although I reported it last year.",
]
PII = [
    "My name is Ravi Testkumar. Policy number POL-100234. Call 9876543210.",
    "I am Meena Sample, email meena@example.com, policy no: HX-55821.",
    "Mr. Arun Demo reported this. Phone +91 98765 01234.",
    "Claimant: Priya Fictive, policy POL/2026/7788.",
]

rows = []
for i in range(1, 101):
    kind = list(DOCS)[(i - 1) % 3]
    docs = DOCS[kind][:]
    incident = date(2026, 1, 1) + timedelta(days=random.randint(0, 270))
    filed = incident + timedelta(days=random.randint(1, 30))
    amount = random.randint(5, 500) * 1000
    desc = TEXT[kind]
    if 41 <= i <= 65 or (i > 84 and i % 2 == 0):
        for d in random.sample(docs, random.randint(1, 2)):
            docs.remove(d)
    if 66 <= i <= 69:
        filed = incident - timedelta(days=5)
    if 74 <= i <= 77:
        desc = f"{TEXT[kind]} {CONFLICT[i - 74]}"
    if 78 <= i <= 81:
        desc = f"{PII[i - 78]} {TEXT[kind]}"
    row = {"claim_id": f"CLM{i:04d}", "policy_type": kind, "claim_amount": amount,
           "incident_date": incident.isoformat(), "filed_date": filed.isoformat(),
           "documents": ";".join(docs), "description": desc}
    if 70 <= i <= 73:
        row[["description", "claim_amount", "documents", "incident_date"][i - 70]] = ""
    if i == 82:
        row["filed_date"] = "2030-01-15"
    if i == 83:
        row["claim_amount"] = 0
    if i == 84:
        row["policy_type"] = "Travel"
    rows.append(row)

os.makedirs("data", exist_ok=True)
with open("data/claims.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)
print("Wrote data/claims.csv with", len(rows), "rows")
