import collector

def affiche_systeme(dictionnaire={}):
    for cle in dictionnaire :
        print (f"{cle} : {dictionnaire[cle]}")

def affiche_cpu(dictionnaire={}):
    for cle in dictionnaire :
        print (f"{cle} : {dictionnaire[cle]}")

def affiche_memoire(dictionnaire={}):
    for cle in dictionnaire :
        print (f"{cle} : {dictionnaire[cle]}")

def affiche_disk(liste=[]):
    for dict in liste:
        for cle, valeur in dict.items():
            if cle == "Total" or cle == "Utilisation":
                valeur = conversion_octet(valeur)
            print (f"{cle} : {valeur}")

def affiche_tout():
    affiche_systeme(collector.collecter_info_systeme())
    affiche_cpu(collector.collecter_cpu())
    affiche_memoire(collector.collecter_memoire())
    affiche_disk(collector.collecter_disques())
    
def conversion_octet(nbre : int | str):
    nbre = int(int(nbre) / 10**9 * 100)/100
    return nbre

affiche_tout()
