# Connexion à la FreeBox via API
# Basé sur l'API Version 15

import requests
import json

# Réseau local
URL_FREEBOX = "http://mafreebox.freebox.fr"


# Functions
def discovery():
    # Récupération des premières infos 
    # Box modèle / API BASE / device name ...
    print("[+] API Discovery ...")
    response = requests.get(URL_FREEBOX + "/api_version")

    if response.status_code != 200 :
        print("[!] Erreur dans la query API")
        exit()

    datas = response.json()

    for data in datas: 
        # @TODO ! Enregistrement bdd
        print(data,":", datas[data])



def auth(password):
    print("[+] Auth ...")
    response = requests.get(URL_FREEBOX + "/api/v8/login")

    if response.status_code != 200:
        print("[!] Erreur dans la query API")
        exit()

    datas = response.json()
    # Récupération du challenge pour l'auth 
    for data in datas: 
        # @TODO ! Enregistrement bdd
        #print(data,":", datas[data])
        if data == "challenge":
            # Récupération challenge - Pour l'auth
            challenge = datas[data]

    # Auth
    response = requests.post(URL_FREEBOX + "/api/v8/login/session/", json={"app_id":"fr.freebox.neobox","password":password}) 
    print(response.json())
        



if __name__ == "__main__":
    print("Starting ...")
    discovery()
    print("Auth ... ")
    auth(password="")
    
