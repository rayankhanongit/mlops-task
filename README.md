# MLOps Technical Assessment

## Overview

This project is a simple MLOps pipeline that processes a CSV dataset containing market price data.

The application:

- Loads configuration from a YAML file
- Validates the input dataset
- Computes a rolling mean over the `close` column
- Generates a binary trading signal
- Calculates execution metrics
- Logs execution details
- Saves the final metrics in JSON format
- Supports execution through Docker

---

## Project Structure

```
mlops-task/
│── run.py
│── config.yaml
│── data.csv
│── requirements.txt
│── Dockerfile
│── README.md
│── metrics.json
└── run.log
```

---

## Requirements

- Python 3.10+
- Docker Desktop (optional for containerized execution)

---

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Project

Execute:

```bash
python run.py \
--input data.csv \
--config config.yaml \
--output metrics.json \
--log-file run.log
```

Windows PowerShell:

```powershell
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

---

## Docker

Build the Docker image:

```bash
docker build -t mlops-task .
```

Run the container:

```bash
docker run --rm mlops-task
```

---

## Output Files

### metrics.json

Example:

```json
{
    "version": "v1",
    "rows_processed": 10000,
    "metric": "signal_rate",
    "value": 0.5123,
    "latency_ms": 17,
    "seed": 42,
    "status": "success"
}
```

### run.log

Contains execution logs including:

- Configuration loading
- Dataset validation
- Rolling mean computation
- Signal generation
- Metrics creation
- Errors (if any)

---

## Error Handling

The application validates:

- Missing configuration values
- Missing input file
- Empty dataset
- Missing `close` column
- Unexpected runtime exceptions

If an error occurs, `metrics.json` is still generated with an appropriate error message.

---

## Author

Rayan Khan