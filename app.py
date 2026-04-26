import streamlit as st
import pickle
import pandas as pd

model = pickle.load(open('model.pkl','rb'))

st.title("Customer Churn Prediction")

gender = st.selectbox("Gender", ['Male','Female'])
SeniorCitizen = st.selectbox("SeniorCitizen", [0,1])
Partner = st.selectbox("Partner", ['Yes','No'])
Dependents = st.selectbox("Dependents", ['Yes','No'])
tenure = st.number_input("Tenure", 0, 100, 1)
PhoneService = st.selectbox("PhoneService", ['Yes','No'])
PaperlessBilling = st.selectbox("PaperlessBilling", ['Yes','No'])
MonthlyCharges = st.number_input("MonthlyCharges", 0.0, 200.0, 50.0)
TotalCharges = st.number_input("TotalCharges", 0.0, 10000.0, 100.0)

MultipleLines = st.selectbox("MultipleLines", ['No phone service','Yes','No'])
InternetService = st.selectbox("InternetService", ['DSL','Fiber optic','No'])
OnlineSecurity = st.selectbox("OnlineSecurity", ['Yes','No','No internet service'])
OnlineBackup = st.selectbox("OnlineBackup", ['Yes','No','No internet service'])
DeviceProtection = st.selectbox("DeviceProtection", ['Yes','No','No internet service'])
TechSupport = st.selectbox("TechSupport", ['Yes','No','No internet service'])
StreamingTV = st.selectbox("StreamingTV", ['Yes','No','No internet service'])
StreamingMovies = st.selectbox("StreamingMovies", ['Yes','No','No internet service'])

Contract = st.selectbox("Contract", ['Month-to-month','One year','Two year'])
PaymentMethod = st.selectbox("PaymentMethod", ['Electronic check','Mailed check','Bank transfer (automatic)','Credit card (automatic)'])

gender = 1 if gender=='Male' else 0
Partner = 1 if Partner=='Yes' else 0
Dependents = 1 if Dependents=='Yes' else 0
PhoneService = 1 if PhoneService=='Yes' else 0
PaperlessBilling = 1 if PaperlessBilling=='Yes' else 0

MultipleLines_No_phone = 1 if MultipleLines=='No phone service' else 0
MultipleLines_Yes = 1 if MultipleLines=='Yes' else 0

InternetService_Fiber = 1 if InternetService=='Fiber optic' else 0
InternetService_No = 1 if InternetService=='No' else 0

OnlineSecurity_No_internet = 1 if OnlineSecurity=='No internet service' else 0
OnlineSecurity_Yes = 1 if OnlineSecurity=='Yes' else 0

OnlineBackup_No_internet = 1 if OnlineBackup=='No internet service' else 0
OnlineBackup_Yes = 1 if OnlineBackup=='Yes' else 0

DeviceProtection_No_internet = 1 if DeviceProtection=='No internet service' else 0
DeviceProtection_Yes = 1 if DeviceProtection=='Yes' else 0

TechSupport_No_internet = 1 if TechSupport=='No internet service' else 0
TechSupport_Yes = 1 if TechSupport=='Yes' else 0

StreamingTV_No_internet = 1 if StreamingTV=='No internet service' else 0
StreamingTV_Yes = 1 if StreamingTV=='Yes' else 0

StreamingMovies_No_internet = 1 if StreamingMovies=='No internet service' else 0
StreamingMovies_Yes = 1 if StreamingMovies=='Yes' else 0

Contract_One = 1 if Contract=='One year' else 0
Contract_Two = 1 if Contract=='Two year' else 0

Payment_Credit = 1 if PaymentMethod=='Credit card (automatic)' else 0
Payment_Electronic = 1 if PaymentMethod=='Electronic check' else 0
Payment_Mailed = 1 if PaymentMethod=='Mailed check' else 0

input_df = pd.DataFrame([{
    'gender': gender,
    'SeniorCitizen': SeniorCitizen,
    'Partner': Partner,
    'Dependents': Dependents,
    'tenure': tenure,
    'PhoneService': PhoneService,
    'PaperlessBilling': PaperlessBilling,
    'MonthlyCharges': MonthlyCharges,
    'TotalCharges': TotalCharges,
    'MultipleLines_No phone service': MultipleLines_No_phone,
    'MultipleLines_Yes': MultipleLines_Yes,
    'InternetService_Fiber optic': InternetService_Fiber,
    'InternetService_No': InternetService_No,
    'OnlineSecurity_No internet service': OnlineSecurity_No_internet,
    'OnlineSecurity_Yes': OnlineSecurity_Yes,
    'OnlineBackup_No internet service': OnlineBackup_No_internet,
    'OnlineBackup_Yes': OnlineBackup_Yes,
    'DeviceProtection_No internet service': DeviceProtection_No_internet,
    'DeviceProtection_Yes': DeviceProtection_Yes,
    'TechSupport_No internet service': TechSupport_No_internet,
    'TechSupport_Yes': TechSupport_Yes,
    'StreamingTV_No internet service': StreamingTV_No_internet,
    'StreamingTV_Yes': StreamingTV_Yes,
    'StreamingMovies_No internet service': StreamingMovies_No_internet,
    'StreamingMovies_Yes': StreamingMovies_Yes,
    'Contract_One year': Contract_One,
    'Contract_Two year': Contract_Two,
    'PaymentMethod_Credit card (automatic)': Payment_Credit,
    'PaymentMethod_Electronic check': Payment_Electronic,
    'PaymentMethod_Mailed check': Payment_Mailed
}])

if st.button("Predict"):
    pred = model.predict(input_df)[0]
    result = "Churn" if pred==1 else "No Churn"
    st.success(result)