import streamlit as st
import pandas as pd
import requests  

st.set_page_config(page_title="Contact App", page_icon="☎️", layout="wide")

st.title("Contact App")
st.write("Welcome to the Contact App! \nHere you can view and manage your contacts. \nClick the button below to load contacts from the API.")

if st.button("Load Contacts"):
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    users = response.json() 
    st.success("Contacts loaded successfully!")
    st.warning("Note: This is a demo app using a placeholder API. The data is static and for demonstration purposes only.")
    
    user_list = []

    for user in users:
        user_data = {
            "ID": user["id"],
            "Name": user["name"],
            "Username": user["username"],
            "Email": user["email"],
            "Phone": user["phone"],
            "City": user["address"]["city"],
            "Company": user["company"]
        }
        user_list.append(user_data) 

    df = pd.DataFrame(user_list)
    st.subheader("User Information")
    st.dataframe(df, use_container_width=True)