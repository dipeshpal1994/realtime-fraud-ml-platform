import json
import urllib.request

request = urllib.request.Request(
    "http://localhost:8000/v1/transactions/score",
    data=b'{"transaction_id":"tx-42","account_id":"acct-7","amount":4200,"country":"ZZ","device_age_days":0,"velocity_1h":8}',
    headers={"content-type": "application/json", "x-api-key": "local-development-key"},
    method="POST",
)
with urllib.request.urlopen(request, timeout=10) as response:
    body = json.load(response)
assert "risk_score" in body, body
print(json.dumps(body, indent=2))
