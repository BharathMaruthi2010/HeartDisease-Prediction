import streamlit as st
import pandas as pd

# Load your data (replace with actual path or database fetch)
df = pd.read_csv(r"C:\Users\DELL\Desktop\RoadToGreatness\Machine Learning\HeartDiseas\notebook\Heart_Disease_Predictions.csv")  # Must contain 'id' and 'Predicted_Heart_Disease'

st.title("Heart Disease Prediction Lookup")

# Input field for ID
user_id = st.number_input("Enter Patient ID", min_value=0, step=1)

# Button to get prediction
if st.button("Get Prediction"):
    if user_id in df['id'].values:
        row = df[df['id'] == user_id].iloc[0]
        prediction = row['Predicted_Heart_Disease']

        if prediction > 1:
            st.error("The person has heart disease.")
        elif prediction > 0:
            st.warning("The person is likely to have heart disease.")
        else:
            st.success("The person is unlikely to have heart disease.")
    else:
        st.info("ID not found in dataset.")
