# 🚀 FastAPI Learning & Insurance Premium Predictor

A comprehensive project showcasing **FastAPI fundamentals** and a **production-ready ML application** for predicting insurance premium categories. This repository contains both learning examples and a fully functional machine learning API with a Streamlit frontend.

---

## 📋 Table of Contents

- [Project Overview](#-project-overview)
- [Project Structure](#-project-structure)
- [Features](#-features)
- [Technologies Used](#-technologies-used)
- [Installation & Setup](#-installation--setup)
- [How to Run](#-how-to-run)
- [API Endpoints](#-api-endpoints)
- [Learning Concepts](#-learning-concepts)

---

## 🎯 Project Overview

This repository is divided into **two main parts**:

### 1️⃣ **FastAPI Learning Examples** (`main.py` & `models/my_pydantic.py`)
- Demonstrates core FastAPI concepts (routing, path parameters, query parameters, HTTP methods)
- Showcases Pydantic for data validation and type checking
- Patient management system with CRUD operations
- Uses mock data from `patients.json`

### 2️⃣ **Insurance Premium Predictor** (`app.py` & `frontend.py`)
- **ML-powered API**: Predicts insurance premium categories (Low/Medium/High) based on user data
- **Streamlit Frontend**: Interactive web interface for making predictions
- **Pre-trained Model**: Uses scikit-learn model saved as `model.pkl`
- **Dataset**: Trained on `insurance.csv` dummy dataset
- **Notebook**: Complete ML pipeline available in `fastapi_ml_model.ipynb`

---

## 📁 Project Structure

```
fastapi/
│
├── main.py                      # FastAPI learning concepts & patient management
├── app.py                       # ML prediction API (Insurance Premium)
├── frontend.py                  # Streamlit UI for predictions
│
├── models/
│   └── my_pydantic.py          # Pydantic examples (EmailStr, validation, type checking)
│
├── patients.json                # Mock patient data for learning
├── insurance.csv                # Dummy dataset for ML model training
├── model.pkl                    # Saved scikit-learn ML model
├── fastapi_ml_model.ipynb      # Jupyter notebook with ML pipeline
│
├── myenv/                       # Virtual environment
├── .gitignore                   # Git ignore file
└── Readme.md                    # This file
```

---

## ✨ Features

### **Learning API (main.py)**
- ✅ GET, POST, PUT, DELETE operations
- ✅ Path parameters and query parameters
- ✅ Pydantic models with computed fields
- ✅ BMI calculation and health verdict
- ✅ Automatic API documentation (Swagger UI)

### **ML Prediction API (app.py)**
- 🤖 Predict insurance premium categories
- 🔒 Input validation with Pydantic
- 🧮 Computed fields (BMI, lifestyle risk, age group, city tier)
- 📊 REST API endpoint for predictions

### **Streamlit Frontend**
- 🎨 User-friendly web interface
- 📝 Form inputs for user data
- 🔮 Real-time prediction display
- 💾 Connects to FastAPI backend

---

## 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| **FastAPI** | High-performance web framework for building APIs |
| **Pydantic** | Data validation and type checking |
| **scikit-learn** | Machine learning model training & prediction |
| **pandas** | Data manipulation and analysis |
| **Streamlit** | Frontend web application |
| **Uvicorn** | ASGI server for running FastAPI |
| **pickle** | Model serialization |

---

## 💻 Installation & Setup

### **Prerequisites**
- Python 3.8+
- pip package manager

### **Step 1: Clone the Repository**
```bash
git clone <your-repo-url>
cd fastapi
```

### **Step 2: Create Virtual Environment**
```bash
python -m venv myenv
```

### **Step 3: Activate Virtual Environment**

**macOS/Linux:**
```bash
source myenv/bin/activate
```

**Windows:**
```bash
myenv\Scripts\activate
```

### **Step 4: Install Dependencies**
```bash
pip install fastapi uvicorn pydantic pandas scikit-learn==1.6.1 streamlit
```

> ⚠️ **Important**: Use `scikit-learn==1.6.1` to match the model version.

---

## 🚀 How to Run

### **Option 1: Run Learning API (Patient Management)**

1. **Start the server:**
   ```bash
   uvicorn main:app --reload
   ```

2. **Access the API:**
   - Base URL: `http://127.0.0.1:8000`
   - Interactive Docs: `http://127.0.0.1:8000/docs`

3. **Available Endpoints:**
   - `GET /` - Welcome message
   - `GET /view` - View all patients
   - `GET /patient/{patient_id}` - Get specific patient
   - `POST /add-patient` - Add new patient
   - `PUT /update-patient/{patient_id}` - Update patient
   - `DELETE /delete-patient/{patient_id}` - Delete patient

---

### **Option 2: Run ML Prediction System**

#### **Step 1: Start the FastAPI Backend**
```bash
uvicorn app:app --reload
```
- API will run at `http://127.0.0.1:8000`
- Test endpoint: `http://127.0.0.1:8000/docs`

#### **Step 2: Start the Streamlit Frontend** (in a new terminal)
```bash
source myenv/bin/activate  # Activate virtual environment
streamlit run frontend.py
```
- Frontend will open at `http://localhost:8501`

#### **Step 3: Make Predictions**
1. Fill in the form (age, weight, height, income, smoker status, city, occupation)
2. Click **"Predict Premium Category"**
3. View the predicted insurance premium category

---

## 📡 API Endpoints

### **Learning API (main.py)**

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Welcome message |
| `GET` | `/view` | Get all patients |
| `GET` | `/patient/{patient_id}` | Get patient by ID |
| `POST` | `/add-patient` | Add new patient |
| `PUT` | `/update-patient/{patient_id}` | Update patient info |
| `DELETE` | `/delete-patient/{patient_id}` | Delete patient |

### **ML API (app.py)**

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/predict` | Predict insurance premium category |

**Request Body Example:**
```json
{
  "age": 30,
  "weight": 70,
  "height": 1.75,
  "income_lpa": 10.0,
  "smoker": false,
  "city": "Mumbai",
  "occupation": "private_job"
}
```

**Response Example:**
```json
{
  "predicted_category": "Medium"
}
```

---

## 📚 Learning Concepts

### **FastAPI Concepts (main.py)**
- ✅ **Routing**: Defining endpoints with decorators
- ✅ **Path Parameters**: Dynamic URL segments (`/patient/{patient_id}`)
- ✅ **Query Parameters**: Optional filters in URL
- ✅ **Request Body**: Accepting JSON data
- ✅ **Response Models**: Structured API responses
- ✅ **HTTP Methods**: GET, POST, PUT, DELETE
- ✅ **Exception Handling**: HTTPException for errors
- ✅ **Auto Documentation**: Swagger UI integration

### **Pydantic Concepts (models/my_pydantic.py)**
- ✅ **Type Validation**: Ensuring correct data types (str, int, float, bool)
- ✅ **Data Validation**: Field constraints using `Field()` (gt, lt, default values, metadata)
- ✅ **Special Types**: `EmailStr` for email validation, `AnyUrl` for URL validation
- ✅ **Field Validators**: Custom validation methods with decorators (e.g., checking email domain)
- ✅ **Model Validators**: Validation for the entire model
- ✅ **Computed Fields**: Auto-calculated properties from existing fields (e.g., BMI from height & weight)
- ✅ **Nested Models**: Pydantic models within other models
- ✅ **Optional Fields**: Using `Optional` type for nullable fields
- ✅ **Literal Types**: Restricting to specific values (e.g., gender, occupation)
- ✅ **Update Models**: Separate Pydantic models for PUT requests with optional fields

### **ML Integration (app.py)**
- ✅ **Model Loading**: Loading pickled scikit-learn models
- ✅ **Feature Engineering**: Creating computed features (BMI, city tier)
- ✅ **Data Transformation**: Converting input to DataFrame
- ✅ **Prediction**: Making ML predictions via API
- ✅ **Production Deployment**: Serving ML models in production

---

## 📝 Notes

- **Model Version**: The `model.pkl` was trained with `scikit-learn==1.6.1`. Make sure to install the exact version to avoid compatibility issues.
- **Mock Data**: `patients.json` contains sample data for learning purposes only.
- **Dataset**: `insurance.csv` is a dummy dataset used for training the ML model.

---

## 🤝 Contributing

Feel free to fork this repository and submit pull requests for improvements!

---

## 📄 License

This project is open-source and available for educational purposes.

---

## 👨‍💻 Author

**Akshat**

Happy Learning! 🎉

