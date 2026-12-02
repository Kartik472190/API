# API
A custom FAST API built from scratch in Python using Flask module, featuring clean endpoints, JSON responses, and secure database integration.


# 🚀 [FAST API ]

A lightweight, custom REST API built from scratch using **Python** and **Flask**. Designed to handle HTTP requests cleanly, return structured JSON data, and demonstrate secure backend architecture.

## ✨ Features
- **RESTful Endpoints:** Supports standard HTTP methods (`GET`, `POST`, `PUT`, `DELETE`).
- **JSON Responses:** Clean, structured payloads ready for web or mobile frontends.
- **Input Validation & Security:** Built with parameterized queries and proper error handling to prevent common vulnerabilities.
- **Lightweight & Fast:** Minimal dependencies for easy local setup and deployment.

## 🛠️ Tech Stack
- **Language:** Python 3
- **Framework:** Flask
- **Database:** [e.g., MySQL / SQLite / None]
- **Tools:** Git, Postman / cURL

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd your-repo-name
   ```

2. **Install dependencies:**
   ```bash
   pip install flask
   ```

3. **Run the API server:**
   ```bash
   python app.py
   ```
   The server will start locally at `http://127.0.0.1:5000`.

## 🔌 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Check API status and welcome message |
| `GET` | `/api/items` | Fetch all records |
| `POST` | `/api/items` | Create a new record (JSON body required) |

### Example Request (`GET /api/items`)
```json
{
  "status": "success",
  "data": [
    {
      "id": 1,
      "name": "Sample Item"
    }
  ]
}
```

## 👨‍💻 Author
Built from scratch by **[Kartik karn]**
