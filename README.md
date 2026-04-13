# Lead Management CLI

A simple command-line lead management system built in Python.
All data is stored locally in a JSON file.

## Features
- Add a new lead
- Show all leads
- Search for a lead by company name
- Change the status of a lead
- Remove a lead

## Data storage

The application stores all data in a `leads.json` file.

Each lead contains the following fields:
- `id`
- `company_name`
- `contact_name`
- `email`
- `status`

New leads are automatically created with the status `new`.

## How to run

1. Open the project folder in the terminal.
2. Install the required package.
3. Run the `main.py` file.

```bash
pip install pydantic
python3 main.py
```
## What this project taught me
- Data validation with Pydantic
- Building a simple CLI application in Python
- Basic CRUD operations
- Structuring a small lead management system