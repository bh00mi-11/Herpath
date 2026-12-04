"""
HERPATH INDIA - Data Collection Script
Downloads official World Bank India indicators (sourced from MoSPI/NSO, UNESCO UIS, ILO)
and checks availability of state-wise PLFS / Education CSVs.
"""
import os
import time
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import pandas as pd

RAW_DIR = os.path.join("data", "raw")
os.makedirs(RAW_DIR, exist_ok=True)

session = requests.Session()
retries = Retry(total=3, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])
session.mount("https://", HTTPAdapter(max_retries=retries))

WB_INDICATORS = {
    "SL.TLF.CACT.FE.ZS": "lfpr_female_ilo",
    "SL.TLF.CACT.MA.ZS": "lfpr_male_ilo",
    "SL.TLF.CACT.FE.NE.ZS": "lfpr_female_national",
    "SL.TLF.CACT.MA.NE.ZS": "lfpr_male_national",
    "SL.UEM.TOTL.FE.ZS": "unemployment_female_ilo",
    "SL.UEM.TOTL.MA.ZS": "unemployment_male_ilo",
    "SL.EMP.TOTL.SP.FE.ZS": "wpr_female_ilo",
    "SL.EMP.TOTL.SP.MA.ZS": "wpr_male_ilo",
    "SE.ADT.LITR.FE.ZS": "literacy_female_adult",
    "SE.ADT.LITR.MA.ZS": "literacy_male_adult",
    "SE.TER.ENRR.FE": "tertiary_enrol_female_gross",
    "SE.TER.ENRR.MA": "tertiary_enrol_male_gross",
    "SE.ENR.TERT.FM.ZS": "tertiary_gpi",
}


def fetch_world_bank_india():
    print("Fetching World Bank India indicators (1990-2024)...")
    records = {}
    for code, col_name in WB_INDICATORS.items():
        url = f"https://api.worldbank.org/v2/country/IND/indicator/{code}?format=json&per_page=100&date=1990:2024"
        resp = session.get(url, timeout=45)
        resp.raise_for_status()
        data = resp.json()
        if len(data) < 2 or data[1] is None:
            print(f"  [WARN] No data for {code}")
            continue
        for row in data[1]:
            year = int(row["date"])
            val = row["value"]
            if year not in records:
                records[year] = {"year": year}
            records[year][col_name] = val
    df = pd.DataFrame(sorted(records.values(), key=lambda x: x["year"]))
    out_path = os.path.join(RAW_DIR, "wb_india_education_employment.csv")
    df.to_csv(out_path, index=False)
    print(f"Saved {out_path} ({len(df)} rows, {len(df.columns)} cols)")
    return df


if __name__ == "__main__":
    fetch_world_bank_india()
