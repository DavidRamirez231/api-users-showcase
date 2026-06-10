# 🌐 Connecting Python to a Web API — Pull, Flatten & Analyze

A portfolio project demonstrating **system integration**: getting Python to pull data from
a *live web API*, then turning the raw, nested response into a clean, analysis-ready table.

## The pipeline
**Call an API → inspect the nested JSON → flatten it with pandas → clean it →
analyze & visualize → export to CSV/Excel.**

The data source is [JSONPlaceholder](https://jsonplaceholder.typicode.com), a free public
API that returns realistic fake user data — ideal for practicing API work with no login or
API key required.

## What I did
1. **Called** the `/users` endpoint with `requests` and safely checked the HTTP status code
2. **Inspected** the raw JSON — nested objects like `address.geo.lat` and `company.name`
3. **Flattened** the nested JSON into a flat table with `pd.json_normalize()`
4. **Cleaned & engineered features** — friendly column names, numeric geo-coordinates,
   extracted email domains
5. **Analyzed & visualized** — email-domain mix and a map of user locations
6. **Exported** the result to CSV and Excel

## Files
| File | What it is |
|------|------------|
| `API_Users_Analysis.ipynb` | The full analysis notebook (start here) |
| `fetch_users.py` | A simple standalone script: pull users → print → save `users.csv` |
| `users_clean.csv` / `users_clean.xlsx` | The cleaned, exported output |
| `requirements.txt` | Python packages used |

## How to run
```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python fetch_users.py                       # the simple script
jupyter notebook API_Users_Analysis.ipynb   # the full notebook
```

## Tools
Python · requests · pandas · matplotlib · openpyxl · Jupyter
