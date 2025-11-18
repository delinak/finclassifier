# Microservice-Style MVP (Single Shared Database)

This project simulates a microservice architecture while keeping a single
shared SQLite database. Each “service” owns a slice of the schema but all
services import the same session helpers from `database/session.py`.

```
backend/
├── database/
│   ├── models.py        # Define User, Transaction, Budget SQLAlchemy models
│   └── session.py       # Shared engine/session helpers (sqlite:///budget_app.db)
│
├── transactions_service/
│   └── service.py       # CSV ingestion, storage, and queries per user
│
├── budget_service/
│   └── service.py       # Budget CRUD + usage summaries per user
│
├── categorization_service/
│   └── service.py       # Wrap ML inference (stateless)
│
├── ml/                  # training + inference helpers
│   ├── train.py
│   ├── rules.py
│   └── models/          # Trained model files (.joblib)
│
└── analyze.py           # Orchestrate a demo run
```

## Useful Commands

```bash
# Train ML models (once)
python -m backend.ml.train

# Run the CLI orchestrator (after you implement the services)
python backend/analyze.py data/samples/transactions_data.csv
```
