
def serie_brute(serie):
    serie_validee=[]
    erreurs={}
    for i in range(len(serie)):
        try:
            valeur=float(serie[i])
            serie_validee.append(valeur)
        except ValueError:
            erreurs[i]=serie[i]
    if len(serie)==len(serie_validee):
        return [True,serie_validee]
    else:
        return [False,erreurs]

def serie_unique(serie,frequence):
    serie_validee=[]
    effectifs=[]
    erreurs={}
    erreurs["frequence"]={}
    erreurs["serie"]={}
    for i in range(len(serie)):
        if serie[i]==None:
            erreurs["serie"][i]=None
        else:
            try:
                xi=float(serie[i])
                serie_validee.append(xi)
            
            except ValueError:
                erreurs["serie"][i]=serie[i]
        if frequence[i]==None:
            erreurs["frequence"][i]=None
        else:
            try:
                ni=int(frequence[i])
                effectifs.append(ni)

            except ValueError:
                erreurs["frequence"][i]=frequence[i]

    if len(serie)==len(serie_validee) and len(serie_validee)==len(effectifs):
        return [True,serie_validee,effectifs]
    else:
        if len(serie)==len(serie_validee):
            return [False,1,erreurs["frequence"]]
        elif len(serie)==len(effectifs):
            return [False,0,erreurs["serie"]]
        else:
            return [2,erreurs]

def serie_groupee(serie,frequence):
    pass

def quali_brute(serie):
    if serie:
        serie_validee=[]
        for valeur in serie:
            if valeur.strip()!="":
                serie_validee.append(valeur.strip().capitalize())
        if serie_validee:
            reference=serie_validee.copy()
            observation=[]
            frequence=[]
            for valeur in serie_validee:
                if valeur not in observation:
                    observation.append(valeur)
            for i in range(len(observation)):
                n=0
                for equivalent in reference:
                    if observation[i]==equivalent:
                        n+=1
                frequence.append(n)
            return [True,observation,frequence]
        else:
            return [False,None]
    else:
        return [False,None]

def quali_unique(obs,freq):
    obs_valides=[]
    freq_valides=[]
    pass
