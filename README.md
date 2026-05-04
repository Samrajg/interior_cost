# 🏠 Interior Cost Prediction System

A simple and practical Machine Learning project that estimates the cost of interior design based on user inputs like area, material quality, city, and design type.
This project was built to demonstrate how ML can be applied to real-world problems in the construction and interior design domain.
---
## 🚀 Project Overview

Planning interior work often starts with one key question:
> “How much will it cost?”
This project answers that using a trained ML model.  
Users can input basic details of a house, and the system predicts an estimated interior cost instantly.
---

## 🧠 How It Works
1. A dataset was created with features like:
   - Area (sqft)
   - Number of rooms
   - Material quality
   - City
   - Design type
2. Data preprocessing was done:
   - Removed null and duplicate values
   - Applied One-Hot Encoding for categorical variables
3. Model training:
   - Initially tried Linear Regression
   - Improved performance using Random Forest Regressor
4. The trained model is saved and used in a Gradio UI for real-time predictions
---

## 📊 Model Performance
- Model Used: Random Forest Regressor  
- Accuracy (R² Score): **~0.90+**
This indicates a strong ability to capture patterns in the dataset.
---

## 🖥️ User Interface
The project includes a simple Gradio-based interface where users can:
- Enter house details
- Select material quality, city, and design
- Instantly get a cost estimate
---

## 🛠️ Tech Stack
- Python
- Pandas & NumPy
- Scikit-learn
- Gradio
---
## 👨‍💻 Author
**Godwin Samraj**

