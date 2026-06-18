# Fake News Detector

AI-powered Fake News Detection System using Machine Learning, FastAPI, React, Ollama LLM explanations, and SQLite database integration.

---

# Features

- Fake vs Real News Prediction
- Machine Learning based text classification
- TF-IDF + Logistic Regression model
- Real-time prediction API using FastAPI
- React frontend integration
- LLM-generated explanations using Ollama
- Web verification support
- SQLite database integration
- Prediction history tracking
- REST API endpoints
- Model evaluation metrics

---

# Project Structure

```text
Fake_News_Detactions-main/
│
├── frontend/              # React frontend
├── backend/               # FastAPI backend
│   ├── main.py
│   ├── routes.py
│   ├── database.py
│   ├── news.db
│   ├── models.py
│   └── middleware.py
│
├── news_detector/         # ML prediction & NLP modules
├── model/                 # Trained ML model files
├── data/                  # Dataset
├── train_model.py         # Model training script
├── requirements.txt
└── README.md
```

---

# Technologies Used

## Backend
- Python
- FastAPI
- SQLite
- Uvicorn

## Frontend
- React.js

## Machine Learning
- Scikit-learn
- Logistic Regression
- TF-IDF Vectorizer
- NLP preprocessing

## AI Integration
- Ollama
- Mistral LLM

---

# Machine Learning Techniques

- Text Cleaning
- Stopword Removal
- TF-IDF Vectorization
- Unigram & Bigram Analysis
- Logistic Regression Classification

---

# Model Evaluation Metrics

- Accuracy
- Precision
- Recall
- F1-Score

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone https://github.com/DivyanshPoothiya/Fake-News-Detector 
cd Fake-News-Detector
```

---

## 2. Install Backend Dependencies

```bash
cd backend
pip install -r requirements.txt
```

---

## 3. Train the Model

```bash
python train_model.py
```

Generated files:

- `model/model.pkl`
- `model/vectorizer.pkl`
- `model/metrics.json`

---

## 4. Run Backend Server

```bash
cd backend
uvicorn main:app --reload
```

Backend runs on:

```text
http://127.0.0.1:8000
```

---

## 5. Run Ollama (Optional)

For AI-generated explanations:

```bash
ollama run mistral
```

---

## 6. Run Frontend

```bash
cd frontend
npm install
npm start
```

Frontend runs on:

```text
http://localhost:3000
```

---

# SQLite Database Integration

This project uses SQLite database to store prediction history.

Whenever a user analyzes news using the `/predict` API, the news text and prediction result are automatically stored in the database.

---

# Database File

```text
backend/news.db
```

---

# Database Table

## history

| Column | Description |
|---|---|
| id | Auto-generated ID |
| news | User news input |
| prediction | Prediction result |

---

# View Prediction History

## API

```text
http://127.0.0.1:8000/history
```

---

# SQLite Terminal Command

```bash
cd backend
sqlite3 news.db "SELECT * FROM history;"
```

---

# API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check |
| POST | `/predict` | Analyze news |
| GET | `/metrics` | Model metrics |
| GET | `/history` | Prediction history |

---

# Example Request

```json
{
  "text": "Scientists discover new planet in habitable zone"
}
```

---

# Example Response

```json
{
  "label": "REAL",
  "prediction": 1,
  "confidence": 0.92
}
```

---

# Test Examples

## Fake News Examples

- "SHOCKING: Secret government conspiracy exposed"
- "Miracle cure eliminates all diseases overnight"
- "Aliens control the government"

## Real News Examples

- "NASA announces successful space mission to Mars"
- "Stock market closes at record high"

---

# Prediction Notes

This project classifies writing patterns, not absolute truth.

A fake article written professionally may still appear real to a small ML model.

For better real-world performance:

- Increase dataset size
- Use full news articles
- Add recent real-world examples
- Continuously retrain the model

---

# Future Improvements

- User Authentication
- Cloud Database
- Live News API Integration
- Admin Dashboard
- Data Visualization
- Export Prediction History
- Deep Learning Models
- Docker Deployment

---

# Author

Divyansh P

---

# License

This project is for educational and research purposes.