import streamlit as st
import pandas as pd 
import matplotlib.pyplot as plt

import os 
dossier = os.path.dirname(__file__)
fichier = os.path.join(dossier, "data.csv")

# Titre 
st.title("Dashboard des ventes")

st.subheader("Analyse des ventes")

# Charger les données
df = pd.read_csv(fichier)
df["Date"] = pd.to_datetime(df["Date"])
df["CA"] = df["Prix"] * df["Quantite"]

# Affichage data 
st.write("Aperçu des données :")


# KPI
ca_total = df["CA"].sum()
nb_ventes = len(df)
panier_moyen = df["CA"].mean()

col1, col2, col3 = st.columns(3)

col1.metric("CA total", f"{ca_total}")
col2.metric("Nombre de ventes", nb_ventes)
col3.metric("Panier moyen", f"{round(panier_moyen, 2)} €")

# Filtre catégorie 
categorie = st.selectbox("Choisir une catégorie", df["Categorie"].unique())
df_filtre = df[df["Categorie"] == categorie]

# Filtre client
client = st.selectbox("Choisir un client", df["Client"].unique())
df_filtre = df[
    (df["Categorie"] == categorie) &
    (df["Client"] == client)
]

st.dataframe(df_filtre)

# Graph dynamique 
ca_produit =df_filtre.groupby("Produit")["CA"].sum()
fig, ax = plt.subplots()
ca_produit.plot(kind="bar", ax=ax)
st.pyplot(fig)

