import os
import zipfile
import shutil
import requests



steamPasta = r"C:\Program Files (x86)\Steam"
depotCache = os.path.join(steamPasta, "depotcache")
luaPasta = os.path.join(steamPasta, "config", "lua")

os.makedirs(depotCache, exist_ok=True)
os.makedirs(luaPasta, exist_ok=True)


arquivoChave = "chaveapi.txt"
chave = ""



if os.path.exists(arquivoChave):
    f = open(arquivoChave, 'r')
    chave = f.read().strip()
    f.close()

else:
    chave = input("coloca a api key: ")
    f = open(arquivoChave, 'w')
    f.write(chave)
    f.close()



while True:
    
    idJogo = input("\nappid do jogo (ou 'sair'): ")
    
    if idJogo == 'sair':
        break
        

    urlReq = "https://hubcapmanifest.com/api/v1/manifest/" + idJogo
    zipJogo = idJogo + ".zip"
    
    req = requests.get(urlReq, headers={'Authorization': 'Bearer ' + chave, 'User-Agent': 'Mozilla/5.0'})
    
    
    f = open(zipJogo, 'wb')
    f.write(req.content)
    f.close()
    
    z = zipfile.ZipFile(zipJogo, 'r')
    

    for i in z.namelist():
        nome = os.path.basename(i)
        
        if ".manifest" in nome:
            origem = z.open(i)
            destino = open(os.path.join(depotCache, nome), "wb")
            shutil.copyfileobj(origem, destino)
            origem.close()
            destino.close()
            

        if ".lua" in nome:
            origem = z.open(i)
            destino = open(os.path.join(luaPasta, nome), "wb")
            shutil.copyfileobj(origem, destino)
            origem.close()
            destino.close()


    z.close()
    os.remove(zipJogo)
    
    print("pronto. instalado")