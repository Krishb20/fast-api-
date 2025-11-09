# FastAPI CRUD Example

This project demonstrates how to build a simple **REST API** using **FastAPI**.  
It includes basic **CRUD (Create, Read, Update, Delete)** operations for managing data, and shows how to interact with API endpoints using JSON.  
This is a beginner-friendly project and is useful for understanding how APIs work in real applications.

---

## 🚀 Tech Stack

- **Python**
- **FastAPI**
- **Uvicorn** (for running the server)
- **Pydantic** (data validation)
- **In-memory List Storage** (No database needed)

---

## ✨ Features

| Feature | Description |
|--------|-------------|
| Create Data | Add new records with POST API |
| Read Data | Retrieve all or specific records |
| Update Data | Modify existing entries |
| Delete Data | Remove records |
| Auto API Docs | Swagger UI available at `/docs` |

---

## 1. Install Dependencies

pip install fastapi uvicorn
## 2 .Start the FastAPI Server
uvicorn main:app --reload

## 3.Open API Documentation (Swagger UI)
http://127.0.0.1:8000/docs

## 4. You can test all API endpoints here interactively.

🖥 Available API Endpoints
| Method | Endpoint      | Description    |
| ------ | ------------- | -------------- |
| POST   | `/items/`     | Add new item   |
| GET    | `/items/`     | Get all items  |
| GET    | `/items/{id}` | Get item by ID |
| PUT    | `/items/{id}` | Update item    |
| DELETE | `/items/{id}` | Delete item    |




