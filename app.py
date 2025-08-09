


import tensorflow as tf
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import precision_recall_curve ,auc, classification_report, confusion_matrix, roc_auc_score
from tensorflow.keras import Sequential, Model
from tensorflow.keras.layers import LSTM, RepeatVector, TimeDistributed, Dense
import streamlit as st


try:
    model = tf.keras.models.load_model('autoencoder_model.keras')
except Exception as e:
    st.error(f"Error loading model: {e}")
    st.stop()

st.title("Credit Card Fraud Detection using Autoencoder")

st.write("Enter the features of a transaction to check for anomalies.")

input_data = {}
for i in range(30):
    input_data[f'V{i+1}'] = st.number_input(f'Enter value for V{i+1}', value=0.0)

input_data['Time'] = st.number_input('Enter value for Time', value=0.0)
input_data['Amount'] = st.number_input('Enter value for Amount', value=0.0)

input_df = pd.DataFrame([input_data])

try:
    df_for_scaler = pd.read_csv('/kaggle/input/creditcardfraud/creditcard.csv')
    features = [c for c  in df_for_scaler.columns if c!='Class']
    scaler = StandardScaler()
    scaler.fit(df_for_scaler[features])

    input_scaled = scaler.transform(input_df)

    seq_len = 10
    n_features = 30 
    input_sequence = np.tile(input_scaled, (seq_len, 1)).reshape(1, seq_len, n_features)


    if st.button("Detect Anomaly"):
        y
        reconstruction = model.predict(input_sequence)
        mse = np.mean(np.power(input_sequence - reconstruction, 2), axis=(1,2))
        error = mse[0]

        threshold = 1.6659 

        st.write(f"Reconstruction Error: {error:.4f}")

        if error > threshold:
            st.error("Anomaly Detected!")
        else:
            st.success("Normal Transaction")

except Exception as e:
    st.error(f"An error occurred during processing: {e}")


st.write("Note: This is a simplified example. A production application would require more robust handling of the scaler and threshold.")
