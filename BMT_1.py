
# import the streamlit library 
from pdb import run

import streamlit as st 

# give a title to our app 

st.title('Welcome to BMI Calculator') 

# TAKE WEIGHT INPUT in kgs 

weight = st.number_input("Enter your weight (in kgs)") 

# TAKE HEIGHT INPUT 

# radio button to choose height format status = st.radio('Select your height format: ', ('cms', 'meters', 'feet'))

if(status == 'cms'):

    height = st.number_input('Centimeters')

 

    try:

        bmi = weight / ((height/100)**2)

    except:

        st.text("Enter some value of height")






try:
    import streamlit
    print("streamlit installed")
except ImportError:
    print("streamlit not installed")


python -m pip install streamlit


