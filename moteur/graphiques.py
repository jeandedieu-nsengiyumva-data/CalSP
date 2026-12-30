import matplotlib.pyplot as plt
import numpy as np
def brute_bar(serie_brute_valide,title="Représentation graphique des données",xlabel="X",ylabel="Y",couleur=None,largeur=0.2):
    if serie_brute_valide[0]==True:
        serie=serie_brute_valide[1]
        obs=[]
        effs=[]

        #Elimination des repetitions
        for observation in serie:
            if observation not in obs:
                obs.append(observation)

        #Construisons donc effs
        for valeur in obs:
            n=0
            for valeur1 in serie:
                if valeur1==valeur:
                    n+=1
            effs.append(n)

        #Construction donc du graphique
         # preparation des donnees
        x=np.array(obs)
        y=np.array(effs)
        arg=np.argsort(x)
        X=x[arg]
        Y=y[arg]
         #Passons donc ala construction
        fig,ax=plt.subplots()
        ax.bar(X,Y,color=couleur,width=largeur)
        ax.set_title(title)
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)

        return fig
    else:
        return None

def eff_bar(serie_brute_valide,title="Représentation graphique des données",xlabel="X",ylabel="Y",couleur=None,largeur=0.2):
    if serie_brute_valide[0]==True:
        xi=serie_brute_valide[1]
        ni=serie_brute_valide[2]
        x=np.array(xi)
        y=np.array(ni)
        arg=np.argsort(x)

        #tableaux bien prepares
        X=x[arg]
        Y=y[arg]

        #Creation du graphique
        fig,ax=plt.subplots()
        ax.bar(X,Y,color=couleur,width=largeur)
        ax.set_title(title)
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)
        return fig 
    else:
        return None

