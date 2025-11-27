#!/usr/bin/python3


import random
import math

x = 1/2
if x==0:
    print("ATTENTION vous utilisez probablement Python2; utiliser Python3")

########## Fonctions fournies diverses #####################
# Fonction partie fractionnaire
def frac(x):
    return x - math.floor(x)

# factorielle: pour les tests
def facto(n):
    f = 1
    for i in range(1,n+1):
        f *= i
    return f

# coefficients binomiaux: pour les tests
def cbino(n,k):
    return facto(n)//facto(k)//facto(n-k)




############### Debut du TM 4 ##########################
# Lancer d'un dé classique (équilibré, 6 faces)
def simuleDe6():
    return random.randint(1,6)

# Lancer de deux dés
def simule2D6():
    x = simuleDe6()
    y = simuleDe6()
    return (x,y)

# Fréquences empiriques pour un dé
def testeDe6(n):
    freq = {}
    for i in range(n):
        resultat = simuleDe6()
        if resultat in freq:
            freq[resultat] += 1
        else:
            freq[resultat] = 1
    for valeur in freq:
        freq[valeur] = freq[valeur] / n
    return freq

# Affichage d'un dictionnaire
def afficheDictionnaire(d):
    l = list(d.keys())
    l.sort()
    for valeur in l:
        print("Clé ",valeur,": fréquence ",d[valeur])


###########################
# Q1: tester la fonction testeDe6
res = testeDe6(1000000) #les resultat sont coherent
# Q2: fonction simulePremierSix

def simulePremierSix():
    res = simuleDe6()
    if res == 6:
        return 1
    return 1 + simuleDe6()


# Q3: fonction testePremierSix

def testePremierSix(n):
    res = 0
    for i in range(n):
        res += simulePremierSix()
    return res / n

# Q4: simulation de trois dés

def simuleTroisDes():
    return (simuleDe6(), simuleDe6(), simuleDe6())


def testeTroisDes(n):
    freq = {}
    for i in range(n):
        resultat = simuleTroisDes()
        if resultat in freq:
            freq[resultat] += 1
        else:
            freq[resultat] = 1
    for valeur in freq:
        freq[valeur] = freq[valeur] / n
    return freq
"""resultat coherent: il y a 6^3 combinaisons equiprobable donc chaque 
combinaison de lancer a une prob de 0.0046 """

# Q5: fréquences empiriques

def frequencesEmpiriques(sim,n):
    freq = {}
    for i in range(n):
        resultat = sim()
        if resultat in freq:
            freq[resultat] += 1
        else:
            freq[resultat] = 1
    for valeur in freq:
        freq[valeur] = freq[valeur] / n
    return freq

#### Simulateurs génériques
#

def genereDe(faces):
    def sim():
        return random.randint(1,faces)
    return sim


# Q6: générateur de Bernoulli

def genereBernoulli(p):
    def sim():
        prob = p * 100
        s = random.randint(1, 100)
        if s <= prob:
            return 1
        return 0
    return sim

bern = genereBernoulli(0.5)
print(bern())
# Q7: génerateur de sommes

def genereSomme(sim1,sim2):
    return None


def genereSommeListe(L):
    return None


# Q8: binomiale

def genereBinomiale(k,p):
    return None


# Q9: generateur de géométriques

def genereGeometrique(p):
    return None


# Q10: Poisson

# Magie noire: Poisson(1)
def simulePoisson1():
    x = math.exp(-1)
    v = random.random()
    k = 0
    while v > x:
        v = v * random.random()
        k = k+1
    return k

# Q10: Poisson, parametre entier

def generePoissonEntier(n):
    return None
    
# Q11: Poisson, parametre fractionnaire

def generePoissonFrac(x):
    return None

# Q12: Poisson, parametre quelconque

def generePoisson(x):
    return None
