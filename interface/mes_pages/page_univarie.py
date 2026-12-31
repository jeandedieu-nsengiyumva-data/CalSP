import streamlit as st 
import matplotlib.pyplot as plt
from validation.validateur_univariee import serie_brute,serie_unique,quali_brute
from moteur.calcul_univariee import destd_brute,destd_unique,quali_freq_brute
from moteur.graphiques import brute_bar,eff_bar
#FONCTIONS UTILES
def aller_vers_output():
    st.session_state["navigation"]="Output"

def actualiser_etat1():
    st.session_state["univarie"]["quantitative"]["colonne1"]["bouton_lancer"]=False
    st.session_state["univarie"]["quantitative"]["colonne2"]["bouton_analyser"]=False
    st.session_state["univarie"]["quantitative"]["sous_onglet1"]["afficher"]=False
    st.session_state["univarie"]["quantitative"]["sous_onglet2"]["afficher"]=False

def actualiser_etat2():
    st.session_state["univarie"]["qualitative"]["column2"]["analyse_qualitative"]=False
    st.session_state["univarie"]["qualitative"]["column1"]["lancer"]=False

# GESTION DE L'ETAT DE SESSION UTILISATEUR
#Analyse
if "univarie" not in st.session_state:
    st.session_state["univarie"]={}

#Onglets
   #-quantitative
if "quantitative" not in st.session_state["univarie"]:
    st.session_state["univarie"]["quantitative"]={}
if "resultat_univarie" not in st.session_state["univarie"]:
    st.session_state["univarie"]["resultat_univarie"]=None
#-qualitative
if "qualitative" not in st.session_state["univarie"]:
    st.session_state["univarie"]["qualitative"]={}


#Colonnes
  #onglet1
if "colonne1" not in st.session_state["univarie"]["quantitative"]:
    st.session_state["univarie"]["quantitative"]["colonne1"]={}
if "colonne2" not in st.session_state["univarie"]["quantitative"]:
    st.session_state["univarie"]["quantitative"]["colonne2"]={}
  
  #onglet2
if "column1" not in st.session_state["univarie"]["qualitative"]:
    st.session_state["univarie"]["qualitative"]["column1"]={}
if "column2"not in st.session_state["univarie"]["qualitative"]:
    st.session_state["univarie"]["qualitative"]["column2"]={}


#Les boutons
   #-onglet1
if "bouton_lancer" not in st.session_state["univarie"]["quantitative"]["colonne1"]:
    st.session_state["univarie"]["quantitative"]["colonne1"]["bouton_lancer"]=False
if "bouton_analyser" not in st.session_state["univarie"]["quantitative"]["colonne2"]:
    st.session_state["univarie"]["quantitative"]["colonne2"]["bouton_analyser"]=False

if "sous_onglet1" not in st.session_state["univarie"]["quantitative"]:
    st.session_state["univarie"]["quantitative"]["sous_onglet1"]={}
if "afficher" not in st.session_state["univarie"]["quantitative"]["sous_onglet1"]:
    st.session_state["univarie"]["quantitative"]["sous_onglet1"]["afficher"]=False

if "sous_onglet2" not in st.session_state["univarie"]["quantitative"]:
    st.session_state["univarie"]["quantitative"]["sous_onglet2"]={}
if "afficher" not in st.session_state["univarie"]["quantitative"]["sous_onglet2"]:
    st.session_state["univarie"]["quantitative"]["sous_onglet2"]["afficher"]=False


  
   #-onglet2
if "analyse_qualitative" not in st.session_state["univarie"]["qualitative"]["column2"]:
    st.session_state["univarie"]["qualitative"]["column2"]["analyse_qualitative"]=False
if "lancer"not in st.session_state["univarie"]["qualitative"]["column1"]:
    st.session_state["univarie"]["qualitative"]["column1"]["lancer"]=False

st.title("Analyse univariée")
st.caption("Étudier une seule variable en toute simplicité")
onglet1,onglet2,onglet3=st.tabs(["Variable quantitative","Variable qualitative","Autres"],key="navigation",on_change="rerun")
with onglet1:
    colonglet1,colonglet2=st.columns([1,2],border=True)

    with colonglet1:
        nature_serie=st.radio("Format des données",["Série brute","Série avec effectifs","Série en classes","Format csv","Format xlsx"],on_change=actualiser_etat1)
        importation=st.selectbox("Importation des données",["Manuelle","Fichier csv","Fichier xlsx"],on_change=actualiser_etat1)
        if st.button("Commencer l'opération",width="stretch",key="commencer1"):
            st.session_state["univarie"]["quantitative"]["colonne1"]["bouton_lancer"]=True
    
    
    if st.session_state["univarie"]["quantitative"]["colonne1"]["bouton_lancer"]:
        if nature_serie=="Série brute":
            if importation=="Manuelle":
                with colonglet2:
                    chaines=st.text_area("Saisissez vos données ici")
                    donnees=list(chaines.split(","))
                    if st.button("Analyse descriptive",key="analyse11"):
                        st.session_state["univarie"]["quantitative"]["colonne2"]["bouton_analyser"]=True

                if st.session_state["univarie"]["quantitative"]["colonne2"]["bouton_analyser"]:
                    #CALCUL
                    donnees_validees=serie_brute(donnees)
                    resultat=destd_brute(donnees_validees)
                    st.subheader("---Résultats---")
                    #PRESENTATION             
                    if resultat[0]==True:
                        sous_onglet_quanti_brute1,sous_onglet_quanti_brute2=st.tabs(["Représentation numérique","Représentation graphique"])
                        
#SOUS ONGLET1 DE L'ONGLET QUANTITATIVE                        
                        with sous_onglet_quanti_brute1:
                            #st.subheader("Analyse des données quantitatives")
                            with st.container(border=True):
                                st.markdown("***:red[Visualisation numérique des données]***")

                                #if resultat[0]==True:
                                type_de_mesure=[mesure for mesure in resultat[1].keys()]
                                # 2 SOUS-COLONNES,L'UNE POUR LA SELECTION DE TYPE DE MESURE ET L'AUTRE AFFICHAGE
                                partie1,partie2=st.columns([1,2],border=True)
                                with partie1:
                                    with st.form(key="formule",border=False):
                                        table_bouleene={}
                                        for mesure in range(len(type_de_mesure)):
                                            valeur=st.checkbox(type_de_mesure[mesure])
                                            table_bouleene[mesure]=valeur
                                        if st.form_submit_button("Valider",width="stretch"):
                                            st.session_state["univarie"]["quantitative"]["sous_onglet1"]["afficher"]=True
                        if st.session_state["univarie"]["quantitative"]["sous_onglet1"]["afficher"]:                                            
                             with partie2:
                                for i in range(len(type_de_mesure)):
                                    if table_bouleene[i]:
                                        st.write("->",type_de_mesure[i])
                                        for cle,value in resultat[1][type_de_mesure[i]].items():
                                            st.write("*",cle,":",value)
# SOUS ONGLET2 DE L'ONGLET QUANTITATIVE ,BRUTE
                        with sous_onglet_quanti_brute2:
                            st.markdown("***:red[Visualisation graphique des données]***")
                            vice_col1,vice_col2=st.columns([1,2],border=True)
    
                            with vice_col1:
                                with st.form(key="personnaliser",border=False):
                                    st.caption("Personnaliser votre graphique")
                                    title=st.text_input("Titre du graphique")
                                    xlabel=st.text_input("Axe horizontal")
                                    ylabel=st.text_input("Axe vertical")
                                    largeur=st.slider("Largeur des batons",min_value=0.1,max_value=1.0,value=0.2,step=0.1)
                                    couleur=st.selectbox("Couleur des batons",["Couleur par défaut","Bleue","Jaune","Orange","Noire",
                                    "Verte","Violet","Rouge","Turquoise","Bordeaux","Argent","Saumon","Cyan","Marron","Or"])
                                    if st.form_submit_button("Afficher le graphique",width="stretch"):
                                        st.session_state["univarie"]["quantitative"]["sous_onglet2"]["afficher"]=True
                        
                        if st.session_state["univarie"]["quantitative"]["sous_onglet2"]["afficher"]:
                                        
                            #Changement des couleurs en couleurs reconnaissables par matplotlib
                            if couleur=="Couleur par défaut":
                                couleur=None
                            elif couleur=="Bleue":
                                couleur="blue"
                            elif couleur=="Jaune":
                                couleur="yellow"
                            elif couleur=="Noire":
                                couleur="black"
                            elif couleur=="Verte":
                                couleur="green"
                            elif couleur=="Orange":
                                couleur="orange"
                            elif couleur=="Violet":
                                couleur="#800080"
                            elif couleur=="Marron":
                                couleur="#A52A2A"
                            elif couleur=="Or":
                                couleur="#FFD700"
                    
                            elif couleur=="Turquoise":
                                couleur="#40E0D0"
                            elif couleur=="Bordeaux":
                                couleur="#800020"
                            elif couleur=="Argent":
                                couleur="#C0C0C0"
                            elif couleur=="Saumon":
                                couleur="#FA8072"
                            elif couleur=="Cyan":
                                couleur="#00FFFF"
                            else:
                                couleur="red"

                            #Atribution des valeurs
                            if title.strip()!="":
                                titlep=title.strip().capitalize()
                            else:
                                titlep="Représentation graphique des données"
                            if xlabel.strip()!="":
                                xlabelp=xlabel.strip().capitalize()
                            else:
                                xlabelp="X"
                            if ylabel.strip()!="":
                                ylabelp=ylabel.strip().capitalize()
                            else:
                                ylabelp="Y"

                            #Affichage du graphique alors

                            resultat=brute_bar(donnees_validees,title=titlep,xlabel=xlabelp,ylabel=ylabelp,largeur=largeur,couleur=couleur)
                            with vice_col2:
                                st.pyplot(resultat)
                                plt.close()
    

                    else:
                        st.error(resultat[1])


            
                    


            elif importation=="Fichier csv":
                with colonglet2:
                    st.write("Fonctionnalité encours de développement")
                pass
            else:
                with colonglet2:
                    st.write("Fonctionnalité encours de développement")
                pass                            
            





        elif nature_serie=="Série avec effectifs":
            if importation=="Manuelle":
                with colonglet2:
                    with st.form(key="Remplissage du tableau",border=True):
                        st.write("Remplir ce tableau")
                        tableau=st.data_editor({"Observations":[]*2,"Effectifs":[]*2},num_rows="dynamic",
                                           column_config={"Observations":st.column_config.NumberColumn(),
                                                          "Effectifs":st.column_config.NumberColumn()})
                        obs=tableau["Observations"]
                        eff=tableau["Effectifs"]
                        if st.form_submit_button("Analyse descriptive",key="analyse12"):
                            st.session_state["univarie"]["quantitative"]["colonne2"]["bouton_analyser"]=True

                if st.session_state["univarie"]["quantitative"]["colonne2"]["bouton_analyser"]:
                    #calcul de la reponse et puis l'affichage des resultats
                    donnees_validees=serie_unique(obs,eff)
                    resultat=destd_unique(donnees_validees)
                    st.subheader("---Résultats---")
                    if resultat[0]==True and resultat[1] is not None:

#SOUS ONGLET1 DE L'ONGLET QUANTITATIVE ,EFFECTIFS
                        sous_onglet_quanti_eff1,sous_onglet_quanti_eff2=st.tabs(["Représentation numérique","Représentation graphique"])
                        with sous_onglet_quanti_eff1:
                            #Visualisation numerique

                            with st.container(border=True):
                                st.markdown("***:red[Visualisation numérique des données]***")

                                #AFFICHAGE DES RESULTATS SOUS-COLONNE1,SOUS-COLONNE2
                                part1,part2=st.columns([1,2],border=True)
                                tab_bouleenne={}
                                tab_type=[type for type in resultat[1].keys()]
                                with part1:
                                    with st.form(key="form2",border=True):
                                        for i in range(len(tab_type)):
                                            val_bool=st.checkbox(tab_type[i])
                                            tab_bouleenne[i]=val_bool
                                        if st.form_submit_button("Valider",width="stretch"):
                                            st.session_state["univarie"]["quantitative"]["sous_onglet1"]["afficher"]=True
                        if st.session_state["univarie"]["quantitative"]["sous_onglet1"]["afficher"]:                    
                            with part2:
                                for j in range(len(tab_type)):
                                    if tab_bouleenne[j]:
                                        st.write("->",tab_type[j])
                                        for mesure,var in resultat[1][tab_type[j]].items():
                                            st.write("*",mesure,":",var)
                                                                                   
#SOUS ONGLET2 DE L'ONGLET QUANTITATIVE ,EFFECTIFS
                         #Visualisation graphique

                        with sous_onglet_quanti_eff2:
                            st.markdown("***:red[Visualisation graphique des données]***")
                            sous_colonne_onglet_quanti_eff1,sous_colonne_onglet_quanti_eff2=st.columns([1,2],border=True)
                            with sous_colonne_onglet_quanti_eff1:
                                st.caption("Personnaliser votre graphique")
                                with st.form(key="form_quanti_eff"):
                                    title=st.text_input("Titre du graphique")
                                    xlabel=st.text_input("Axe horizontal")
                                    ylabel=st.text_input("Axe vertical")
                                    largeur=st.slider("Largeur des batons",min_value=0.1,max_value=1.0,value=0.2)
                                    couleur=st.selectbox("Couleur des batons",["Couleur par défaut","Bleue","Jaune","Orange","Noire",
                                    "Verte","Violet","Rouge","Turquoise","Bordeaux","Argent","Saumon","Cyan","Marron","Or"])
                                    if st.form_submit_button("Afficher le graphique",width="stretch"):
                                        st.session_state["univarie"]["quantitative"]["sous_onglet2"]["afficher"]=True 
                        if st.session_state["univarie"]["quantitative"]["sous_onglet2"]["afficher"]:                                      
                                    #Convertion des couleurs
                            if couleur=="Couleur par défaut":
                                couleur=None
                            elif couleur=="Bleue":
                                couleur="blue"
                            elif couleur=="Jaune":
                                couleur="yellow"
                            elif couleur=="Noire":
                                couleur="black"
                            elif couleur=="Verte":
                                couleur="green"
                            elif couleur=="Orange":
                                couleur="orange"
                            elif couleur=="Violet":
                                couleur="#800080"
                            elif couleur=="Marron":
                                couleur="#A52A2A"
                            elif couleur=="Or":
                                couleur="#FFD700"
                            
                            elif couleur=="Turquoise":
                                couleur="#40E0D0"
                            elif couleur=="Bordeaux":
                                couleur="#800020"
                            elif couleur=="Argent":
                                couleur="#C0C0C0"
                            elif couleur=="Saumon":
                                couleur="#FA8072"
                            elif couleur=="Cyan":
                                couleur="#00FFFF"
                            else:
                                couleur="red"

                                        #Attribution des valeurs au graphique
                            if title.strip()!="":
                                titlep=title.strip().capitalize()
                            else:
                                titlep="Représentation graphique des données"
                            if xlabel.strip()!="":
                                xlabelp=xlabel.strip().capitalize()
                            else:
                                xlabelp="X"
                            if ylabel.strip()!="":
                                ylabelp=ylabel.strip().capitalize()
                            else:
                                ylabelp="Y"

                                        #Affichage alors
                            with sous_colonne_onglet_quanti_eff2:
                               fig=eff_bar(donnees_validees,title=titlep,largeur=largeur,couleur=couleur,xlabel=xlabelp,ylabel=ylabelp)
                               st.pyplot(fig)
                               plt.close()
                            
                    else:
                        with st.container(border=True):
                            st.error(resultat[1])
                







            elif importation=="Fichier csv":
                with colonglet2:
                    st.write("Fonctionnalité encours de développement")
                pass
            else:
                with colonglet2:
                    st.write("Fonctionnalité encours de développement")
                pass                            


        elif nature_serie=="Série en classes":
            if importation=="Manuelle":
                with colonglet2:
                    st.write("Fonctionnalité encours de développement")
                pass
            elif importation=="Fichier csv":
                with colonglet2:
                    st.write("Fonctionnalité encours de développement")
                pass
            else:
                with colonglet2:
                    st.write("Fonctionnalité encours de développement")
                pass                            


        elif nature_serie=="Fichier csv":
            if importation=="Manuelle":
                with colonglet2:
                    st.write("Fonctionnalité encours de développement")
                pass
            elif importation=="Fichier csv":
                with colonglet2:
                    st.write("Fonctionnalité encours de développement")
                pass

            else:
                with colonglet2:
                    st.write("Fonctionnalité encours de développement")
                pass                            


        else:
            if importation=="Manuelle":
                with colonglet2:
                    st.write("Fonctionnalité encours de développement")
                pass
            elif importation=="Fichier csv":
                with colonglet2:
                    st.write("Fonctionnalité encours de développement")
                pass
            else:
                with colonglet2:
                    st.write("Fonctionnalité encours de développement")
                pass                           

with onglet2:
    colonne1,colonne2=st.columns([1,2],border=True)
    with colonne1:
        choix_serie=st.radio("Format des données",["Série brute","Série avec effectifs","Format csv","Format xlsx"],on_change=actualiser_etat2)
        choix_importation=st.selectbox("Importation des données",["Manuelle","Fichier csv","Fichier xlsx"],key="importation",on_change=actualiser_etat2)
        if st.button("Commencer l'opération",key="commencer2"):
            st.session_state["univarie"]["qualitative"]["column1"]["lancer"]=True

    if st.session_state["univarie"]["qualitative"]["column1"]["lancer"]:
        if choix_serie=="Série brute":
            if choix_importation=="Manuelle":
                with colonne2:
                    entrees=st.text_area("Saisissez vos données ici ")
                    entrees_liste=list(entrees.split(","))
                    if st.button("Analyse qualitative",key="analyse21"):
                        st.session_state["univarie"]["qualitative"]["column2"]["analyse_qualitative"]=True
                if st.session_state["univarie"]["qualitative"]["column2"]["analyse_qualitative"]:
                    #PREPARATION DE LA REPONSE POUR L'ONGLET RESULTAT
                    donnees_validees=quali_brute(entrees_liste)
                    resultat=quali_freq_brute(donnees_validees)
                    st.subheader("---------------------------Résultats---------------------")
                    if resultat[0]==True:
                        sous_onglet_quali_brute1,sous_onglet_quali_brute2=st.tabs(["Représentation numérique","Représentation graphique"])
                        
#SOUS ONGLET1 DE L'ONGLET QUALITATIF ,BRUTE                        
                        with sous_onglet_quali_brute1:
                            with st.container(border=True):
                                st.markdown("***:red[Le tableau des effectifs et des fréquences]***")
                                st.dataframe({"Observations":resultat[1],
                                              "Effectifs":resultat[2],
                                                 "Pourcentage":resultat[3]})

                        
#SOUS ONGLET2 DE L'ONGLET QUALITATIF ,BRUTE                        
                        with sous_onglet_quali_brute2:
                            with st.container(border=True):

                                st.markdown("***:red[Fonctionnalité encours de développement]***")
                                
                        
                        
                    else:
                        st.error(resultat[1])

                        


            elif choix_importation=="Fichier csv":
                with colonne2:
                    st.write("Fonctionnalité encours de développement")
                pass
            else:
                with colonne2:
                    st.write("Fonctionnalité encours de développement")
                pass





        elif choix_serie=="Série avec effectif":
            with colonne2:
                st.write("Fonctionnalité encours de développement")
            pass

        elif choix_serie=="Format csv":
            with colonne2:
                st.write("Fonctionnalité encours de développement")
            pass

        else:
            with colonne2:
                st.write("Fonctionnalité encours de développement")
            pass
