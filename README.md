# 💻 Laptop Price Prediction using Machine Learning

This project is a **Machine Learning web application** that predicts the price of a laptop based on its specifications. The model is trained using a laptop dataset and deployed as an interactive web app using **Streamlit**.

The goal of this project is to demonstrate the complete **ML workflow**, including data preprocessing, feature engineering, model training, and deployment.

## 🚀 Features

* Predict laptop prices based on specifications
* Interactive **Streamlit web interface**
* Machine Learning model trained using **Scikit-learn**
* Data preprocessing and feature engineering
* Model serialization using **Pickle**

## 🧠 Machine Learning Workflow

1. Data Cleaning and Preprocessing
2. Feature Encoding and Scaling
3. Train-Test Split
4. Model Training using Scikit-learn
5. Model Saving with Pickle
6. Web App Deployment using Streamlit

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Matplotlib / Seaborn (for data visualization)

## 📂 Project Structure

```
laptop-price-predictor/
│
├── laptop_data.csv
├── train_model.py
├── laptop-app.py
├── model.pkl
├── columns.pkl
└── requirements.txt
```

## ▶️ How to Run the Project

1. Clone the repository

```
git clone https://github.com/yourusername/laptop-price-predictor.git
```

2. Install dependencies

```
pip install -r requirements.txt
```

3. Run the Streamlit application

```
python -m streamlit run laptop-app.py
```

4. Open the app in your browser

```
http://localhost:8501
```

## 📊 Dataset

The dataset contains various laptop specifications such as RAM, screen size, processor type, GPU, and weight, which are used to train the prediction model.

## 🎯 Future Improvements

* Improve model accuracy using advanced algorithms
* Add more laptop features for prediction
* Deploy the app online using Streamlit Cloud or Render
* Improve UI/UX of the web interface

---

✨ This project demonstrates the integration of **Machine Learning models with web applications** for real-world prediction systems.
