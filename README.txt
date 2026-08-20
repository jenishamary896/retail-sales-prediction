Retail Sales Prediction System

Project Overview
----------------
This project predicts retail sales using Machine Learning. Users can enter product and regional details through a Streamlit dashboard and receive real-time sales predictions. The prediction model is deployed using FastAPI and integrated with the frontend.

Technologies Used
-----------------
- Python
- Pandas
- NumPy
- Scikit-Learn
- FastAPI
- Streamlit
- Joblib

Project Files
-------------
- app.py                     -> Streamlit Frontend
- api.py                     -> FastAPI Backend
- sales_prediction_model.pkl -> Trained ML Model
- encoders.pkl               -> Label Encoders
- requirements.txt           -> Required Packages

How to Run
----------

1. Install dependencies

pip install -r requirements.txt

2. Run Backend API

python -m uvicorn api:app --reload

3. Run Frontend

python -m streamlit run app.py

4. Open Browser

Frontend:
http://localhost:8501

Backend API:
http://127.0.0.1:8000

Project Workflow
----------------
1. Load trained machine learning model.
2. Accept user input from Streamlit dashboard.
3. Send input data to FastAPI.
4. Process data and generate prediction.
5. Display predicted sales value to the user.

