# 📰 Fake News Detection (Full Stack)

This project is a **Fake News Detection System** built with a **FastAPI backend** and a **React frontend**.  
The backend serves machine learning models (Random Forest & Naive Bayes), while the frontend provides a user-friendly interface.

---

## 📂 Project Structure

```
Fake-News-Detection/
│── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── inference.py
│   │   ├── models/ (trained ML models)
│── frontend/
│   ├── src/
│   │   ├── App.js
│   ├── package.json
│── README.md
```

---

## ⚙️ Backend Setup (FastAPI)

1. Navigate to the backend folder:
   ```bash
   cd backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   source venv/bin/activate  # Linux/Mac
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the FastAPI server:
   ```bash
   uvicorn app.main:app --reload --port 8080
   ```

5. Verify it’s running:  
   Open [http://127.0.0.1:8080](http://127.0.0.1:8080)

---

## 🎨 Frontend Setup (React)

1. Navigate to the frontend folder:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the React dev server:
   ```bash
   npm start
   ```

4. Open [http://localhost:3000](http://localhost:3000) to use the app.

---

## 🔗 API Endpoints

- **Root Check**
  ```http
  GET /
  ```
  Response:
  ```json
  { "message": "Fake News Detection API is running!" }
  ```

- **Prediction**
  ```http
  POST /predict/
  ```
  Request Body:
  ```json
  {
    "text": "Some news text here...",
    "model": "rf"
  }
  ```
  Response:
  ```json
  {
    "model": "rf",
    "prediction": "FAKE"
  }
  ```

---

## 🧑‍💻 Models Available
- `rf` → Random Forest  
- `nb` → Naive Bayes  

You can select which model to use from the frontend dropdown.

---

## ✅ Requirements

Backend (`requirements.txt`):
```
fastapi
uvicorn
scikit-learn
pandas
numpy
joblib
```

Frontend:
```
react
react-dom
```

---

## 🚀 Usage

1. Start **backend** → [http://127.0.0.1:8080](http://127.0.0.1:8080)  
2. Start **frontend** → [http://localhost:3000](http://localhost:3000)  
3. Enter text, choose model, and check if the news is **REAL or FAKE**.

---

## 📌 Notes

- Ensure backend is running **before** frontend.  
- CORS is already configured for React (port 3000).  
- Update models in `backend/app/models/` if retrained.  

---

Happy Hacking 🎉
