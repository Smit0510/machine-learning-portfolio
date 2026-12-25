import streamlit as st
import pandas as pd
import pickle as pk


lg = pk.load(open('lg.pkl','rb'))
S = pk.load(open('s.pkl','rb'))

st.header('Purchased prediction App')

Age = st.slider('Choose age',0, 60)
Salary = st.number_input('Choose Salary', 0, 150000)


if st.button("Predict"):
    pred_data = pd.DataFrame([[Age, Salary]], columns=["Age", "Salary"])
    pred_data.columns = pred_data.columns.astype(str)
    
    pred_scaled = S.transform(pred_data)
    predict = lg.predict(pred_scaled)

    if predict[0] == 1:
        st.markdown("Item Purchased")
    else:
        st.markdown("Item Not Purchased")
