# PyAnalytics: Local Automation & Data Processing Hub

## Week 3 – SQLite Database and Command-Line Interface

### Project Description
PyAnalytics is a Python-based expense management system that stores and manages expense records using SQLite.

### Features
- SQLite database integration.
- Create and manage expense records.
- Import existing CSV expense data.
- Avoid duplicate CSV imports.
- Display all expenses.
- Calculate category-wise expense totals.
- Generate monthly expense summaries.
- Add expenses using command-line arguments.
- Validate inputs and handle errors.
- Use parameterized SQL queries to prevent SQL injection.

### Technologies Used
- Python
- SQLite3
- CSV
- Argparse
- Ruff

### Project Structure
```text
PyAnalytics/
│
├── main.py
├── tracker.py
├── storage.py
├── db.py
├── expenses.db
├── data/
│   ├── expenses.csv
│   └── report.json
└── README.md
```

### How to Run

**1. Clone the repository**
```bash
git clone https://github.com/hari70136/PyAnalytics.git
```

**2. Open the project folder**
```bash
cd PyAnalytics
```

**3. Import CSV data**
```bash
python main.py import data/expenses.csv
```

**4. Display all expenses**
```bash
python main.py list
```

**5. Display category totals**
```bash
python main.py summary
```

**6. Display monthly summary**
```bash
python main.py summary --month 2025-03
```

**7. Add a new expense**
```bash
python main.py add --date 2026-12-15 --category Food --description "Lunch" --amount 150
```

**8. Display available commands**
```bash
python main.py --help
```

### Week 3 Learning Outcomes
- Learned SQLite database operations.
- Implemented INSERT and SELECT queries.
- Used parameterized SQL queries.
- Integrated CSV data with SQLite.
- Implemented command-line interfaces using argparse.
- Practiced exception handling and input validation.

### Developer
Developed as part of the SkillMe Python Internship Program.
