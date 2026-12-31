import statistics as s
import numpy as np
from validation.validateur_univariee import quali_brute
def destd_brute(element_de_la_validation):
    if element_de_la_validation[0]==True:
        liste=element_de_la_validation[1]
        stats={}
        stats["Mesure de position"]={}
        stats["Mesure de dispersion"]={}
        stats["Mesure d'asymétrie"]={}
        stats["Mesure d'aplatissement"]={}
        stats["Mesure de la concentration"]={}

        #POSITION 
        stats["Mesure de position"]["Moyenne"]=round(s.mean(liste),3)
        stats["Mesure de position"]["Médiane"]=round(s.median(liste),3)
        modes=s.multimode(liste)
        nb_distinctes=len(set(liste))
        if len(modes)==nb_distinctes and nb_distinctes>1:
            stats["Mesure de position"]["Mode"]="Aucun mode"
        elif len(modes)==1:
            stats["Mesure de position"]["Mode"]=round(modes[0],3)
        else:
            stats["Mesure de position"]["Mode"]=";".join(str(round(m,3)) for m in modes)
        stats["Mesure de position"]["Minimum"]=min(liste)
        stats["Mesure de position"]["Maximum"]=max(liste)

        #DISPERSION
        stats["Mesure de dispersion"]["Etendue"]=round(stats["Mesure de position"]["Maximum"]-stats["Mesure de position"]["Minimum"],3)
        stats["Mesure de dispersion"]["Variance"]=round(s.variance(liste),3)
        stats["Mesure de dispersion"]["Ecart-type"]=round(s.stdev(liste),3)
        stats["Mesure de dispersion"]["Coefficient de variation"]=round(stats["Mesure de dispersion"]["Ecart-type"]/stats["Mesure de position"]["Moyenne"],3)
        stats["Mesure de dispersion"]["Quartile 1"]=round(s.quantiles(liste,n=4)[0],3)
        stats["Mesure de dispersion"]["Quartile 2"]=round(s.quantiles(liste,n=4)[1],3)
        stats["Mesure de dispersion"]["Quartile 3"]=round(s.quantiles(liste,n=4)[2],3)

        #ASYMETRIE ET APLATISSEMENT
        #CALCUL DES MOMENTS:
          #-moments centres  d'ordre 3 et4
        som3=0
        som4=0
        for i in range(len(liste)):
            som3+=(liste[i]-stats["Mesure de position"]["Moyenne"])**3
            som4+=(liste[i]-stats["Mesure de position"]["Moyenne"])**4

        m3=round(som3/len(liste),3)
        m4=round(som4/len(liste),3)

        stats["Mesure d'asymétrie"]["Moment centré d'ordre 3"]=m3
        stats["Mesure d'aplatissement"]["Moment centré d'ordre 4"]=m4
        e=stats["Mesure de dispersion"]["Ecart-type"]
        if e!=0:
            stats["Mesure d'asymétrie"]["Indice de d'asymétrie"]=round(m3/(e**3),3)
            stats["Mesure d'aplatissement"]["Indice d'aplatissement"]=round(m4/(e**4),3)
        else:
            stats["Mesure d'asymétrie"]["Indice de d'asymétrie"]="N'existe pas,variance nulle"
            stats["Mesure d'aplatissement"]["Indice d'aplatissement"]="N'existe pas,variance nulle"


        #CONCENTRATION
        liste1=liste.copy()
        somme=0
        for valeur1 in liste:
            for valeur2 in liste1:
                somme+=abs(valeur1-valeur2)
        denominateur=((len(liste))**2)*2*stats["Mesure de position"]["Moyenne"]
        indice=round(somme/denominateur,3)

        stats["Mesure de la concentration"]["Indice de la concentration"]=indice


        return [True,stats]
    else:
        
        error=element_de_la_validation[1]
        rapport=str(len(error))+" erreurs detectees:"
        for position,erreur in error.items():
            rapport+="< "+str(erreur)+" > a la position "+str(position+1)+","
        return [False,rapport]

def destd_unique(element_de_la_validation):
    if element_de_la_validation[0]==True:
        xi=element_de_la_validation[1]
        ni=element_de_la_validation[2]
        liste=[]
        for i in range(len(xi)):
            for repetition in range(ni[i]):
                liste.append(xi[i])
        if len(liste)>=2:
            stats={}
            stats["Mesure de position"]={}
            stats["Mesure de dispersion"]={}
            stats["Mesure d'asymétrie"]={}
            stats["Mesure d'aplatissement"]={}
            stats["Mesure de la concentration"]={}

        #POSITION 
            stats["Mesure de position"]["Moyenne"]=round(s.mean(liste),3)
            stats["Mesure de position"]["Médiane"]=round(s.median(liste),3)
            modes=s.multimode(liste)
            nb_distinctes=len(set(liste))
            if len(modes)==nb_distinctes and nb_distinctes>1:
                stats["Mesure de position"]["Mode"]="Aucun mode"
            elif len(modes)==1:
                stats["Mesure de position"]["Mode"]=round(modes[0],3)
            else:
                stats["Mesure de position"]["Mode"]=";".join(str(round(m,3)) for m in modes)
            stats["Mesure de position"]["Minimum"]=min(liste)
            stats["Mesure de position"]["Maximum"]=max(liste)

        #DISPERSION
            stats["Mesure de dispersion"]["Etendue"]=round(stats["Mesure de position"]["Maximum"]-stats["Mesure de position"]["Minimum"],3)
            stats["Mesure de dispersion"]["Variance"]=round(s.variance(liste),3)
            stats["Mesure de dispersion"]["Ecart-type"]=round(s.stdev(liste),3)
            stats["Mesure de dispersion"]["Coefficient de variation"]=round(stats["Mesure de dispersion"]["Ecart-type"]/stats["Mesure de position"]["Moyenne"],3)
            stats["Mesure de dispersion"]["Quartile 1"]=round(s.quantiles(liste,n=4)[0],3)
            stats["Mesure de dispersion"]["Quartile 2"]=round(s.quantiles(liste,n=4)[1],3)
            stats["Mesure de dispersion"]["Quartile 3"]=round(s.quantiles(liste,n=4)[2],3)

        #ASYMETRIE ET APLATISSEMENT
        #CALCUL DES MOMENTS:
          #-moments centres  d'ordre 3 et4
            som3=0
            som4=0
            for i in range(len(liste)):
                som3+=(liste[i]-stats["Mesure de position"]["Moyenne"])**3
                som4+=(liste[i]-stats["Mesure de position"]["Moyenne"])**4

            m3=round(som3/len(liste),3)
            m4=round(som4/len(liste),3)

            stats["Mesure d'asymétrie"]["Moment centré d'ordre 3"]=m3
            stats["Mesure d'aplatissement"]["Moment centré d'ordre 4"]=m4
            e=stats["Mesure de dispersion"]["Ecart-type"]
            if e!=0:
                stats["Mesure d'asymétrie"]["Indice de d'asymétrie"]=round(m3/(e**3),3)
                stats["Mesure d'aplatissement"]["Indice d'aplatissement"]=round(m4/(e**4),3)
            else:
                stats["Mesure d'asymétrie"]["Indice de d'asymétrie"]="N'existe pas,variance nulle"
                stats["Mesure d'aplatissement"]["Indice d'aplatissement"]="N'existe pas,variance nulle"



        #CONCENTRATION
            liste1=liste.copy()
            somme=0
            for valeur1 in liste:
                for valeur2 in liste1:
                    somme+=abs(valeur1-valeur2)
            denominateur=((len(liste))**2)*2*stats["Mesure de position"]["Moyenne"]
            indice=round(somme/denominateur,3)

            stats["Mesure de la concentration"]["Indice de la concentration"]=indice


            return [True,stats]    
        else:
            return [True,None]    
    elif element_de_la_validation[0]==False:
        if element_de_la_validation[1]==0:
            rapport=str(len(element_de_la_validation[2]))+" erreurs detectees pour les observations:"
            for position,erreur in element_de_la_validation[2].items():
                rapport+="< "+str(erreur)+" > a la ligne "+str(position+1)+","
            return [False,rapport]
        else:
            rapport=str(len(element_de_la_validation[2]))+" erreurs detectees pour les effectifs:"
            for position,erreur in element_de_la_validation[2].items():
                rapport+="< "+str(erreur)+" > a la ligne "+str(position+1)+","
            return [False,rapport]
    else:
        rapport=str(len(element_de_la_validation[1]["serie"])+len(element_de_la_validation[1]["frequence"]))+" erreurs detectees:"
        rapport+="[observations]{ "
        for position,erreur in element_de_la_validation[1]["serie"].items():
            rapport+="< "+str(erreur)+" >a la ligne "+str(position+1)+","
        rapport+=" },[effectifs]{ "
        for index,error in element_de_la_validation[1]["frequence"].items():
            rapport+="< "+str(error)+" > a la ligne "+str(index+1)+","
        rapport+=" }"
        return [False,rapport]

def quali_freq_brute(element_de_la_validation):
    if element_de_la_validation[0]==True:
        obs=element_de_la_validation[1]
        eff=element_de_la_validation[2]
        somme=sum(eff)
        per=[float(round(x*100/somme,3)) for x in eff]
        obs.append("Total")
        eff.append(somme)
        per.append(round(sum(per),0))
        return [True,obs,eff,per]
    else:
        return [False,None]

def quali_freq_unique(element_de_la_validation):
    pass

def tableau_statistique_brute_unique(element_de_la_validation):
    if element_de_la_validation[0]==True:
        tableau={}
        if len(element_de_la_validation)==3:
            #bloc d'instructions sur la serie de type eff
            xi=np.array(element_de_la_validation[1])
            ni=np.array(element_de_la_validation[2])
            N=np.sum(xi)
            moy=round(np.sum(xi*ni)/N,3)
            Ni=[]
            fi1=ni/N
            fi=[float(round(x,3)) for x in fi1]
            Fi=[]
            f=0
            n=0
            for i in range(len(fi)):
                f+=fi[i]
                n+=ni[i]
                Fi.append(f)
                Ni.append(n)
            nixi=ni*xi
            nixi2=ni*xi*xi
            nidi3=ni*(xi-moy)**3
            nidi4=ni*(xi-moy)**4

            #Attribuons les valeurs au tableau
            tableau["xi"]=xi
            tableau["ni"]=ni
            tableau["Ni"]=Ni
            tableau["fi"]=fi
            tableau["Fi"]=Fi
            tableau["nixi"]=nixi
            tableau["nixi2"]=nixi2
            tableau["ni(xi-mu)3"]=nidi3
            tableau["ni(xi-mu)4"]=nidi4
            


        
        
        if len(element_de_la_validation)==2:
            #bloc d'instructions sur la serie de type brute
            pass





        
    else:
        #bloc d'instructions de montrer les les erreurs lors de la saisie 
        pass
   




        

