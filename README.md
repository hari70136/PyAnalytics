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

---

## Week 4 – Flask Web Application and Automated Testing

### Project Description
Extended PyAnalytics into a Flask-based web application to manage expenses through a simple browser interface.

### Features
- Interactive expense dashboard.
- Display total spending and category-wise totals.
- View all expense records.
- Filter expenses by month.
- Add new expenses through an HTML form.
- Validate dates and expense amounts.
- Reject zero and negative amounts.
- Store expense records using SQLite.
- Automated testing using pytest.

### Technologies Used
- Python
- Flask
- SQLite3
- HTML
- CSS
- Pytest

### Project Structure
```text
PyAnalytics/
│
├── app.py
├── main.py
├── tracker.py
├── storage.py
├── db.py
├── test_app.py
├── requirements.txt
├── expenses.db
├── templates/
│   ├── index.html
│   ├── expenses.html
│   └── add.html
├── data/
│   ├── expenses.csv
│   └── report.json
└── README.md
```

### How to Run the Flask Application

**1. Install dependencies**
```bash
python -m pip install -r requirements.txt
```

**2. Start the Flask server**
```bash
python -m flask --app app run --debug
```

**3. Open in browser**
```text
http://127.0.0.1:5000
```

### Run Automated Tests
```bash
python -m pytest -v
```

### Week 4 Test Results
- Dashboard loading test – PASSED
- Add expense test – PASSED
- Negative amount validation – PASSED
- Zero amount validation – PASSED

**Total: 4 tests passed.**

### Week 4 Learning Outcomes
- Learned Flask application development.
- Connected Flask with SQLite.
- Created HTML forms and web pages.
- Implemented monthly expense filtering.
- Practiced server-side input validation.
- Learned automated testing using pytest.
