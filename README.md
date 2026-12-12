# jrba-programmer-urk23cs7135
JRBA Programmer Assignment - Vaigai Parcel Service

# Vaigai Parcel Service (VPS)

## Project Description

Vaigai Parcel Service is a Python-based parcel management application. It validates parcel bookings, calculates delivery charges, finds the shortest delivery routes and generates booking reports.

## Technologies Used

- Python
- Data Structures and Algorithms
- Object-Oriented Programming
- CSV and JSON
- Pytest

## Project Features

- Parcel booking validation
- Parcel charge calculation
- Searching and sorting algorithms
- Shortest route calculation using Dijkstra's algorithm
- CSV file processing
- JSON report generation
- Monthly billing calculations
- Automated testing

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install the requirements:

```bash
pip install -r requirements.txt
```

## How to Run

| Command | Description |
|---|---|
| `python vps.py summary data/bookings.csv` | Displays valid bookings, rejected rows, total charges and service counts. |
| `python vps.py export data/bookings.csv out/report.json` | Exports booking details and summary information to JSON. |
| `python vps.py route Tiruchirappalli Madurai` | Finds the shortest route between two towns. |

To specify a different roads file:

```bash
python vps.py route Tiruchirappalli Madurai --roads data/roads.csv
```

## Run Automated Tests

```bash
python -m pytest -v
```

## Run Benchmark

```bash
python bench.py
```

## Repository

GitHub: https://github.com/haranizz/jrba-programmer-urk23cs7135

Project tests verified successfully: 15 passed.