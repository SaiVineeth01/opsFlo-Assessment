# OpsFlo – AI Developer Technical Assessment

## Project Overview

This repository contains two completed tasks for the OpsFlo AI Developer Technical Assessment.

- **Task 1:** Intelligent Maintenance Agent (AI + SQL)
- **Task 5:** Structured Tool Calling & Function Execution

## Technologies Used

Python, Google Gemini API, Pydantic, SQLite, SQL and Python Logging.

## Project Structure

opsFlo-Assessment/
│
├── task1/
│   ├── main.py
│   ├── database.py
│   ├── maintenance.db
│   └── gemini_test1/
│
├── task5/
│   ├── main.py
│   └── tool_calls.log
│
├── .env
├── .env.example
├── .gitignore
└── README.md

## Installation

Install dependencies:

```bash
python -m pip install google-genai python-dotenv pydantic
```

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_api_key_here
```

Do not upload your actual API key to GitHub.

## Task 1 – Intelligent Maintenance Agent

- Accepts natural-language maintenance complaints.
- Classifies issues as Electrical, Mechanical, Sensor or Unknown.
- Assigns Low, Medium or High priority.
- Returns validated JSON output.
- Stores results in an SQLite database.

**Run:**

```bash
cd task1
python database.py
python main.py
```

**Sample input:** Motor is overheating and making unusual noise.

**Sample output:** Mechanical, High.

## Task 5 – Structured Tool Calling

Implemented three Python functions:

1. `calculate_downtime()` – Calculates downtime cost.
2. `estimate_repair_cost()` – Calculates repair cost.
3. `generate_summary()` – Generates a maintenance report summary.

Gemini selects the appropriate function, provides arguments, and Python executes it. Pydantic validates arguments, and the application returns structured JSON.

Tool decisions, arguments and results are recorded in `tool_calls.log`.

**Run:**

```bash
cd task5
python main.py
```

## Assumptions and Trade-offs

- Gemini is used for AI-based classification and tool calling.
- SQLite is used as a lightweight SQL database.
- Pydantic ensures structured data validation.
- The tool functions use straightforward Python logic.

## Future Improvements

- Add comprehensive error handling and automated testing.
- Use PostgreSQL for larger applications.
- Improve logging, monitoring and security.
- Enhance classification with domain-specific data.

