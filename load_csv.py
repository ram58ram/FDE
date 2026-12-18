import csv
import json
import dotenv , os

"""
Write load_csv.py. It reads data/expenses.csv and writes
data/expenses.json.

  - Use csv.DictReader.
  - Convert id to int and amount to float inside a try/except
    ValueError. A row that cannot be converted is skipped.
  - Skip a row if amount is zero or negative.
  - Skip a row if its id was already loaded (keep the FIRST one).
  - An empty employee becomes None (JSON null). Do NOT skip it.
    The chef will mark it INVALID later.
  - Every loaded row gets "status": "PENDING".
  - Write the list with json.dump (indent=2).
  - Print a summary line.
"""
dotenv.load_dotenv("./.env")
CSV_PATH = os.getenv("CSV_FILE_PATH")
JSON_PATH = os.getenv("JSON_FILE_PATH")

## loading csv data
def load_csv_data():   
    print(f"Loading CSV data from {CSV_PATH}...")
    print(f"Writing JSON data to {JSON_PATH}...")
    loaded_ids = []
    loaded_rows = []
    skip_rows = []

    with open(CSV_PATH, mode="r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            try:
                row_id = int(row['id'])
                amount = float(row['amount'])
            except ValueError:
                skip_rows.append(row['id'])
                continue  # Skip rows that cannot be converted

            if amount <= 0 or row_id in loaded_ids:
                skip_rows.append(row['id'])
                continue  # Skip rows with non-positive amount or duplicate id

            loaded_ids.append(row_id)
            employee = row['employee'] if row['employee'] else None
            loaded_rows.append({
                "id": row_id,
                "amount": amount,
                "employee": employee,
                "category": row['category'],
                "status": "PENDING"
            })
    print(f"Total Loaded {len(loaded_rows)} rows, skipped {len(skip_rows)} , skipped rows are {skip_rows} from {CSV_PATH} to {JSON_PATH}.")
    return loaded_rows


## write loaded csv data to json file
def write_csv_to_json():
    loaded_rows = load_csv_data()
    with open(JSON_PATH, 'w', encoding='utf-8') as json_file:
        json.dump(loaded_rows, json_file, indent=2)
    

write_csv_to_json()

def read_json_data():
    with open(JSON_PATH, 'r', encoding='utf-8') as json_file:
        data = json.load(json_file)
    return data