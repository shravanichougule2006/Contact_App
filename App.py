import requests 
import streamlit as st
import pandas as pd

st.set_page_config(page_title= "contact App", page_icon= "🌸")

st.title(" # contact App using APIs # ")

st.write("Click the button below to Fetch the User Data  from APIs")

if st.button("Fetch Data"):
    st.success("Data fetched successfuly ")
    st.warning("this is warning ")
    st.error("this is error ")

    user_list = []

    response = requests.get("https://jsonplaceholder.typicode.com/users")
    users = response.json()
    
    for user in users:
        
        user_data = {

            "ID" : user["id"],
            " Name" : user["name"],
            "username " : user["username"],
            "email " : user["email"],
            "phone " : user["phone"],
            "city " : user["address"]["city"],
            "company " : user["company"]
           

        }
        
        user_list.append(user_data)

    df = pd.DataFrame(user_list)
    st.subheader(" User Information")
    st.dataframe(df, use_container_width= True)
    