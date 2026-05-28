import streamlit as st
import json
import read_data 
from PIL import Image

col1, col2 = st.columns(2)


with col1:
   st.title("EKG App")
   st.header("Versuchsperson auswählen")

   person_dict = read_data.load_person_data()
   person_names = read_data.get_person_list(person_dict)
   
   st.session_state.current_user = st.selectbox('Versuchsperson',options = person_names, key="sbVersuchsperson")
   
   if st.session_state.current_user in person_names:
        data = read_data.find_person_data_by_name(st.session_state.current_user)

        if data and data.get("picture_path"):
            st.session_state.picture_path = data["picture_path"]
        else:
            st.session_state.picture_path = None
            
            
        if data:
            st.subheader("Personendaten")

            st.write("**Vorname:**", data["firstname"])
            st.write("**Nachname:**", data["lastname"])
            st.write("**Geburtsjahr:**", data["date_of_birth"])

        
            st.write("**EKG Tests:**")
            for test in data["ekg_tests"]:
                st.write(f"- {test['date']} → {test['result_link']}")
        else:
            st.warning("Keine Daten gefunden.")



with col2:
    if st.session_state.picture_path:
        image = Image.open("../" + st.session_state.picture_path)
        st.image(image, caption=st.session_state.current_user)
    else:
        st.warning("Kein Bild ausgewählt.")
    

