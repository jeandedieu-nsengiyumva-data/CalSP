import streamlit as st 
import pandas as pd
from validation.validateur_probabilite import valide_triangle_pascal
from moteur.calcul_probabilite import cal_triangle_pascal
st.title("Analyse probabiliste")
donnees=valide_triangle_pascal(7,7)
resultat=cal_triangle_pascal(donnees)
st.write("Fonctionnalité encours de développement")
if resultat is not None:
    df=pd.DataFrame(resultat)
    st.write("Par défaut:")
    st.markdown("***:green[Triangle de pascal]***")
    st.write(df)
else:
    st.error(resultat)