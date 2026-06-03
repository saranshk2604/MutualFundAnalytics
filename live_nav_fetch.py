import requests
import pandas as pd
from pathlib import Path

codes = [
    119551,  # SBI Bluechip
    120503,  # ICICI Bluechip
    118632,  # Nippon Large Cap
    119092,  # Axis Bluechip
    120841   # Kotak Bluechip
]

output_dir = Path("data/raw/live_nav")
output_dir.mkdir(exist_ok=True)

for code in codes:

    print(f"\nFetching {code}...")

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    if response.status_code != 200:
        print("Failed")
        continue

    data = response.json()

    scheme_name = data["meta"]["scheme_name"]

    print("Scheme:", scheme_name)

    df = pd.DataFrame(data["data"])

    filename = output_dir / f"{code}.csv"

    df.to_csv(filename, index=False)

    print("Saved:", filename)