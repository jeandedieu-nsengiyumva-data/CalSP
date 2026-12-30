import math as m
from validation.validateur_probabilite import combinaison

# CALCULS SUR LES LOIS DE PROBABILITE
def cal_binom(donnees_valides):
    if donnees_valides is not None:
        binom={}
        k=donnees_valides[0]
        n=donnees_valides[1]
        p=donnees_valides[2]

        #PROBABILITE DE MASSE

        prob=round(combinaison(k,n)*m.pow(p,k)*m.pow(1-p,n-k),4)
        binom["Probabilité de masse"]=prob

        #PROBABILITE CUMULEE
        probc=0
        for i in range(k+1):
            probc+=combinaison(i,n)*m.pow(p,i)*m.pow(1-p,n-i)
        binom["Probabilité cumulée"]=round(probc,4)

        # MOYENNE,VARIANCE ET ECART-TYPE
        moy=round(n*p,3)
        var=round(n*p*(1-p),3)
        ecart=round(m.sqrt(n*p*(1-p)),3)
        binom["Espérance mathématique"]=moy
        binom["Variance"]=var
        binom["Ecart-type"]=ecart

        # VALEUR QUANTILE

        return binom
    else:
        return None


def cal_poisson(element_valide):
    if element_valide is not None:
        pass
    else:
        return None




#LES OBJETS UTILES EN PROBABILITES
def cal_triangle_pascal(valeurs_valides):
    if valeurs_valides is not None:
        p=valeurs_valides[0]
        n=valeurs_valides[1]
        triangle={}
        for colonne in range(p+1):
            colon=[]
            for ligne in range(n+1):
                if colonne<=ligne:
                    colon.append(int(combinaison(colonne,ligne)))
                else:
                    colon.append("-")
            triangle[colonne]=colon
        return triangle
    else:
        return None
