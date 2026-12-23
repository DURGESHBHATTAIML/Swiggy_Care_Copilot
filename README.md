# Swiggy Care Copilot

## Overview

This project was developed as part of the AI/ML Certificate Course conducted by Vishleshan i-Hub, IIT Patna.

Swiggy Care Copilot demonstrates a customer-care assistance system using synthetic food-delivery data.

The project contains six connected components:

- Part A: Data preparation, data auditing and exploratory analysis.
- Part B: Refund-risk prediction using machine learning.
- Part C: Customer ticket classification using text analytics.
- Part D: Policy retrieval using TF-IDF and cosine similarity.
- Part E: Rule-based care agent with session memory.
- Part F: REST API using FastAPI.

The data is synthetic and does not contain real Swiggy customer information.

## Setup

Requirements:

- Python 3.12
- Git
- Python dependencies listed in requirements.txt

Install dependencies:

    py -m pip install -r requirements.txt

Run the API:

    py -m uvicorn src.api:app --host 127.0.0.1 --port 8000

API documentation:

    http://127.0.0.1:8000/docs

No paid API service is required.

## How to reproduce

From the repository root, install dependencies and execute the available scripts in order.

1. Install dependencies:

    py -m pip install -r requirements.txt

2. Generate the synthetic dataset:

    py src/generate_data.py

3. Execute the data preparation script:

    py src/data.py

4. Run exploratory data analysis:

    py src/eda.py

5. Train the refund-risk model:

    py src/train_refund.py

6. Train the ticket classifier:

    py src/train_tickets.py

7. Run policy retrieval:

    py src/policy_retrieval.py

8. Run the agent demonstration:

    py src/agent.py

9. Start the API:

    py -m uvicorn src.api:app --host 127.0.0.1 --port 8000

The API can be tested using the interactive documentation.

The commands above describe the intended workflow. Full clean-environment reproduction has not yet been independently verified.

## Repository layout

- src/generate_data.py: Synthetic data generation.
- src/data.py: Data processing and feature preparation.
- src/eda.py: Exploratory data analysis.
- src/train_refund.py: Refund-risk model training.
- src/train_tickets.py: Customer ticket classification.
- src/policy_retrieval.py: Policy retrieval.
- src/agent.py: Agent and session memory.
- src/api.py: FastAPI application.
- data/raw/: Synthetic source data and policy document.
- data/processed/: Processed orders dataset.
- model/: Trained machine-learning models.
- docs/: Evaluation reports and documentation.
- requirements.txt: Python dependencies.

## Versions used

- Python: 3.12.10
- FastAPI: 0.168.4
- Uvicorn: 0.58.0
- Other library versions: See requirements.txt

## Model evaluation

The ticket-classification baseline produced:

- Accuracy: 0.9778
- Macro F1: 0.9768
- Weighted F1: 0.9778

These results are from synthetic data and should not be interpreted as real-world performance.

Refund-risk model metrics are recorded in docs/refund_model_report.md.

## Limitations

- Synthetic data may not represent real customer behavior.
- The trained models are not production validated.
- Policy retrieval uses lexical similarity and may miss relevant passages.
- The agent uses rule-based tool selection.
- Agent memory is temporary and is not isolated across API users.
- The project has not been deployed as a production service.
- Additional end-to-end and clean-environment testing is recommended.