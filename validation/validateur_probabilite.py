import math as m
# MES FONCTIONS

def entier_positif(nombre):
    try:
        val=int(nombre)
        if val<0:
            return False
        else:
            return True
    except ValueError:
        return False

def prob(nombre):
    try:
        val=float(nombre)
        if val>=0 and val<=1:
            return True
        else:
            return False
    except ValueError:
        return False

def factorielle(nombre):
    if entier_positif(nombre):
        nombre_entier=int(nombre)
        fact=1
        if nombre_entier<=1:
            fact=1
        else:
            for i in range(1,nombre_entier+1):
                fact=fact*i
        return fact 
    else:
        return None

def combinaison(k,n):
    if entier_positif(k) and entier_positif(n) and entier_positif(n-k):
        comb=factorielle(n)/(factorielle(k)*factorielle(n-k))
        return comb
    else:
        return None
    
def arrangement(k,n):
    if entier_positif(k) and entier_positif(n) and entier_positif(n-k):
        arr=factorielle(n)/factorielle(n-k)
        return arr
    else:
        return None



#LES LOIS DE PROBABILITES USUELLES


def valide_binomiale(k,n,p):
    if entier_positif(k) and entier_positif(n) and prob(p):
        kv=int(k)
        nv=int(n)
        pv=float(p)
        return [kv,nv,pv]
    else:
        return None
    
def valide_geometrique(succes,p):
    pass

def valide_hypergeometrique():
    pass

def valide_poisson(lamb):
    try:
        h=float(lamb)
        if h>=0:
            return h
        else:
            return None

    except ValueError:
        return None
    

def valide_normale():
    pass

def valide_exponentielle():
    pass


# LES OBJETS EN PROBABILITE

  #Triangle de Pascal
def valide_triangle_pascal(p,n):
    if entier_positif(n) and entier_positif(p):
        pv=int(p)
        nv=int(n)
        return [pv,nv]
    else:
        return None

   #LES TABLES

