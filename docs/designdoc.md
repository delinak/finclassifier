Budget Design Doc

Overview
A personal budgeting web app that imports and auto-categorizes banking transactions, using ML + rules and tracks spending vs monthly budget. 

Elevator Pitch: Stay Aware and transparent with your spending

Non functional requirements:
Data Persistence across sessions
Secure Data Handling
Scalable for transactions
Reliable - no data loss
Explainable categorization
model accuracy target (e.g., >80%)
retraining frequency (weekly / monthly)
fallback behavior (unknown category → “other”)

Functional Requirements: 
User uploads a CSV transaction
System parses and stores transaction records
ML categorizes each transaction
User sets monthly budget per category
System flags overspending trends
Send monthly summaries
Key Components Backend: 
Auth Service
Connects to defined sources (apis, websites)
Cleans and stores raw product data (calorie information, ingredient)
Handles failures and retry logic
Communicates with AI analysis service via a message queue

*Transactions Service
Process CSV
Stores raw transactional data
Calls categorization engine
Exposes queries (totals by month)

*Machine Learning Classification Service
Responsibilities:
Train an ML model on labeled historical data.
Expose inference via an API (HTTP/REST).
Persist model artifacts (S3 or local storage).
Re-train periodically using new user-corrected labels.
Data flow diagram (update as text):
Client → Transaction Service → ML Classification Service → Category DB → UI

*Notifications Service
email/app alerts when nearing/exceeding budgets
Schedule monthly summaries
Bank integration connector
Plaid integration
Secure token handling
Analytics 
Trends over time
Saving insights
Spending predictions

Shared Component:
Database System
postgresSQl
Event Queue ( Kafka )
New transaction ingested -> triggers ML
Budget percent change -> triggers notification
Work flow
[Scraper Service] → [Redis-Queue] -> [AI Analysis Service] → DB → [API Gateway] → Client
Tech Stack
Language & AI tool
 Python and categorization model
API gateway:
FastAPI/Express.js
Database: 
PostgreSQL
Infrastructure and storage
Local -> cloud (docker+ kubernetes)
Version Control:
Github (public repo)
Machine Learning Approach:
 Phase 1: rule-based (keyword vendor matching).
 Phase 2: simple ML classifier (logistic regression or random forest).
 Phase 3: fine-tune categories based on user edits.
Training uses past labeled transactions.

Features Roadmap:
Phase 1 — CORE MVP 
Purpose: prove end to end flow
Scope: Fetch store and clean, run ML rule based categorizaation, compute spending per category, compare against static budgets, print summary alerts, microservice communication
UI: command line
Backend Impact: Database Schema, data pipeline , analysis logic, categorization module

Phase 2 — Web dashboard
Purpose: front end, expose backend endpoints
Scope: Flask/FastAPI backend with REST APIS
UI: react tailwind UI
Backend Impact: CLI endpoints to API endpoints, integrate lightweight ORM, separate layers

Phase 3 — Interactivity and customizations
Scope
Let user override categories manually.
Store corrections and retrain model.
Simulate multiple months or datasets.
Showcase / UI
Editable tables or forms in web UI.
Recalculate budgets dynamically.
Backend Impact
Add “category override” endpoint.
Add retraining script on overrides.
Begin modularizing microservices.

Phase 4 — Real-time & Notifications (Simulated)
Goal: Add asynchronous logic and background tasks.
Scope
Trigger alerts (console or email) when thresholds hit.
Background job to check budgets daily.
Mock “live” spending updates.
Showcase / UI
UI notifications or progress bars for budget use.
Backend Impact
Add job queue (Celery, APScheduler).
Event-driven notification logic.


Future Enhancements  
Migration from web app to mobile app
Authentication 
Continuous syncing, real time budget and spending
User gets notification for spending threshold
User customizations - manual override categories, frequency of notifications and threshold
Analytics and trend prediction
Connection to banking system
CI/CD pipeline
AI integration

Potential Risks & Roadblocks
Data quality
Model accuracy
Security
Bank integration complexity
Scaling
Notification timelines