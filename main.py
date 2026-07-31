import csv
import os
from tournament import *
import argparse as ap


dicUsers = {}
dicArt = {}
dicAlb = {}
dicTrk = {}

artistsList = []
albunsList = []
tracksList = []

parser = ap.ArgumentParser()

parser.add_argument("--users", type=str, nargs="+", required=False, help="Arquivos CSV dos usuários", default=os.listdir("users"))
parser.add_argument("--scrob", type=int, required=False, help="Quantidade mínima de scrobbles", default=50)

args = parser.parse_args()


print(args.users)

print(args.scrob)

for i in args.users:
    name = i[:-4]
    dicUsers[name] = 0
    temp = {}



    with open('users/' + i , newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)    
        for r in reader:
            dicUsers[name]+=1

            if r['album_mbid'] == "":
                if r['album'] == "":
                    continue
                r['album_mbid'] = r['album']

            if r['album_mbid']=="241110af-9f3e-4085-ba9d-e118a1e5daca":
                r['album_mbid']="365bf904-620c-459f-a6f3-0cbbb114ad49"
                r['album'] = "OMOIDE IN MY HEAD 1 ~BEST & B-SIDES~"
                r['artist'] = "NUMBER GIRL"

            elif r['album_mbid']=="NUM－HEAVYMETALLIC 15th Anniversary Edition":
                r['album_mbid']="NUM HEAVYMETALLIC"
                r['album']="NUM HEAVYMETALLIC"
                r['artist'] = "NUMBER GIRL"
            
            elif r['album_mbid']=="Daydream Nation (Remastered Original Album)":
                r['album_mbid']="f1bce399-f5ba-4520-80a7-3d3b85329caf"
                r['album']="Daydream Nation"
                r['artist'] = "Sonic Youth"
            
            elif r['album_mbid']=="Daydream Nation (Deluxe Edition)":
                r['album']="Daydream Nation"
            
            elif r['album_mbid']=="Unknown Pleasures (Collector's Edition)":
                r['album_mbid']="0f55dca9-b076-4fe6-a028-6e5cf85a4f92"
                r['album']="Unknown Pleasures"
                r['artist'] = "Joy Division"
            
            elif r['album_mbid']=="Uma Tarde Na Fruteira (15th Anniversary Deluxe Edition)":
                r['album_mbid']="Uma Tarde Na Fruteira"
                r['album']="Uma Tarde Na Fruteira"
                r['artist'] = "Jupiter Apple"
            
            elif r['album_mbid']=="La Grasa de las Capitales: Edición 40º Aniversario (2019 Remasterizado)":
                r['album_mbid']="23ab77ef-44bf-4581-8686-885df119dc81"
                r['album']="La Grasa de las Capitales: Edición 40º Aniversario"
                r['artist'] = "Serú Girán"
               

            #r['album'].lower().replace(' ','')

            if dicAlb.get(r['album_mbid']) == None:
                dicAlb[r['album_mbid']] = Album(name, r['album'], r['album_mbid'], r['artist'])
            
            else:
                dicAlb[r['album_mbid']].add(name)
                if dicAlb[r['album_mbid']].total==args.scrob:
                    albunsList.append(dicAlb[r['album_mbid']])


print(len(albunsList))
t = Tournament()
t.start(albunsList)