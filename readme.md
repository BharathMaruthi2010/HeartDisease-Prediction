# Heart Disease Prediction System

An end-to-end machine learning project that predicts the likelihood of heart disease using a **RandomForestClassifier**, detailed **Exploratory Data Analysis (EDA)**, and a clean **Streamlit UI** for user interaction.

---

## 🚀 Project Overview

This project demonstrates the full lifecycle of a machine learning solution—from data exploration to model building and deployment through a lightweight interface. The system predicts whether a person is unlikely, likely, or confirmed to have heart disease based on medical attributes.

---

## 📊 Exploratory Data Analysis (EDA)

Key steps performed during EDA:

* Dataset structure examination and cleaning
* Distribution analysis of important features (age, cholesterol, blood pressure, etc.)
* Detection and handling of missing values
* Correlation heatmaps to identify important predictors
* Visualization of feature interactions and target trends

These insights informed feature selection and improved overall model performance.

---

## 🤖 Machine Learning Model

A **RandomForestClassifier** was used based on its:

* Robustness against overfitting
* High predictive performance
* Ability to handle non-linear feature interactions

**Model Output:** Predictions are stored in a column named `Predicted_Heart_Disease`.

Prediction Logic:

* `prediction > 1` → The person **has** heart disease.
* `prediction > 0` → The person is **likely** to have heart disease.
* `else` → The person is **unlikely** to have heart disease.

---

## 🖥️ Streamlit User Interface

A simple and intuitive UI was built using Streamlit.

### Features:

* Input box to enter a patient **ID**
* System fetches prediction from the dataset
* Displays a clear message based on model output:

  * **Unlikely to have heart disease**
  * **Likely to have heart disease**
  * **Has heart disease**

### How to Run the UI:

```bash
streamlit run heart_disease_ui_streamlit.py
```

---

## 🛠 Tech Stack

* Python
* Pandas, NumPy
* Scikit-learn
* Matplotlib, Seaborn
* Streamlit

---

## 📂 Project Structure

```
├── data
│   └── heart_data.csv
├── notebooks
│   └── EDA.ipynb
├── models
│   └── random_forest_model.pkl
├── heart_disease_ui_streamlit.py
├── README.md
└── requirements.txt
```

---

## 📈 Future Improvements

* Deploy UI on a cloud platform (Streamlit Cloud / Render / Hugging Face)
* Add probability scores for interpretability
* Integrate SHAP for feature importance explanations
* Connect to a live database instead of static CSV

---

## 🤝 Contributions

Contributions, suggestions, and pull requests are welcome!

---

## 📬 Contact

Feel free to reach out for discussions, improvements, or collaborations.
