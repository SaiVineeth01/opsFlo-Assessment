# OpsFlo – AI Developer Technical Assessment

## Project Overview

This repository contains two selected tasks for the OpsFlo AI Developer Technical Assessment.

- **Task 1:** Intelligent Maintenance Agent (AI + SQL)
- **Task 5:** Structured Tool Calling and Function Execution

## Technologies Used

Python, Google Gemini API, Pydantic, SQLite, SQL and Python Logging.

## Project Structure

```text
opsFlo-Assessment/
├── task1/
│   ├── main.py
│   ├── database.py
│   └── gemini_test1.py
├── task5/
│   └── main.py
├── .env.example
├── .gitignore
└── README.md
```

## Installation

Install the required packages:

```bash
python -m pip install google-genai python-dotenv pydantic
```

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_api_key_here
```

Add your own Gemini API key. Never upload the actual `.env` file to GitHub.

## Task 1 – Intelligent Maintenance Agent

Features:
- Accepts natural-language maintenance complaints.
- Classifies issues as Electrical, Mechanical, Sensor or Unknown.
- Assigns Low, Medium or High priority.
- Returns validated JSON output.
- Stores results in an SQLite database.

**Run the application:**

```bash
cd task1
python database.py
python main.py
```

**Sample input:**

Motor is overheating and making unusual noise.

**Sample output:**

- Category: Mechanical
- Priority: High

## Task 5 – Structured Tool Calling

Three Python functions are implemented:

1. `calculate_downtime()` – Calculates downtime cost.
2. `estimate_repair_cost()` – Calculates repair cost.
3. `generate_summary()` – Generates a maintenance report summary.

Gemini selects the appropriate function and provides arguments. Python executes the selected function, while Pydantic validates the arguments.

The application returns structured JSON output. Model decisions, tool arguments and final responses are recorded in `tool_calls.log`.

**Run the application:**

```bash
cd task5
python main.py
```

**Sample input:**

Calculate downtime for 5 hours at 1000 per hour.

**Sample result:**

```json
{
    "tool_name": "calculate_downtime",
    "arguments": {
        "hours": 5,
        "cost_per_hour": 1000
    },
    "result": 5000
}
```

## Assumptions and Trade-offs

- Gemini is used for AI-based classification and function calling.
- SQLite is used as a lightweight SQL database.
- Pydantic is used for structured argument validation.
- Simple Python functions perform the calculations and report generation.

## Future Improvements

- Add automated testing and comprehensive error handling.
- Use PostgreSQL for larger applications.
- Improve logging, monitoring and security.
- Enhance classification using domain-specific data.
