# Créer un user

import time

import streamlit as st

from utils.api_client import api_client
from utils.log_init import get_page_logger

logger = get_page_logger("create_user")

st.set_page_config(page_title="Créer un compte")

if st.button("Retour au menu"):
    st.switch_page("pages/home.py")

st.title("Créer un compte")

username = st.text_input("Identifiant")
password = st.text_input("Mot de passe", type="password")

if st.button("Créer"):
    reponse = api_client.post("/user/", json={"username": username, "pwd": password})
    if reponse["status_code"] == 200:
        st.success("Compte créé")
        time.sleep(1)
        st.switch_page("pages/home.py")
    elif reponse["status_code"] == 400:
        st.error("Cet identifiant est déjà utilisé, veuillez en choisir un autre")
    else:
        st.error(f"Erreur {reponse['status_code']}")
