import streamlit as st
import numpy as np
import pandas as pd
import pickle

loaded_model=pickle.load(open('C:/Users/Krishna/OneDrive/Desktop/AssignmentFront-end/model-2/trained_model.sav','rb'))

# Page Config
st.set_page_config(page_title="Loan Prediction System", page_icon="🏦", layout="centered")

# Custom CSS


# Title
st.title("🏦 Loan Approval Prediction")
st.markdown("### Please fill in the details below to check loan eligibility")

def loan_prediction(input_data):
    input_data_numpy=np.asarray([input_data])
    input_data_reshaped=input_data_numpy.reshape(1,-1)
    prediction=loaded_model.predict(input_data_reshaped)
    print(prediction)
    if(prediction[0]==0):
        return 'loan Approval'
    else:
        return 'Loan Rejected'
        
def main():
    # Layout using columns
    with st.container():
        col1, col2 = st.columns(2)

        with col1:
            married = st.selectbox("Marital Status", ["Married", "Unmarried"])
            education = st.selectbox("Education", ["Graduate", "Not Graduate"])
            area=st.selectbox("Select your Area",["Rural","semi-urban","Urban"])
            applicant_income = st.number_input("Applicant Income for Month(₹)", min_value=0, step=1000)
            married_num = 1 if married == "Yes" else 0
            education_num = 1 if education == "Graduate" else 0
            if area=="Urban":
                area_num=2
            elif area=="semi-urban":
                area_num=1
            else:
                area_num=0

        with col2:
            
            coapplicant_income = st.number_input("Coapplicant Income for Month(₹)", min_value=0, step=1000)
            loan_amount = st.number_input("Loan Amount in Rupees(₹)", min_value=0, step=1000)
            loan_term = st.number_input("Loan Term (Days)", min_value=120, step=60)
            credit_history = st.selectbox("Credit History", ["Yes", "No"])
            credit_num= 1 if credit_history =="No" else 0
        
    diagnosis=''
    if(st.button(" Predict")):
        diagnosis=loan_prediction([married_num,education_num,applicant_income,coapplicant_income,loan_amount,loan_term,credit_num,area_num])
        
    st.success(diagnosis)
    
    
    
if __name__=='__main__':
    main()

