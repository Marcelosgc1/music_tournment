import math
import random

from imageHandler import *
from classes import Album
from bracket import draw_bracket

class Battle:
    lut1 : Album
    lut2 : Album
    vencedor = ''

    def __init__(self, lut1:Album, lut2:Album):
        self.lut1 = lut1
        self.lut2 = lut2
        if self.lut2.name==None:
            self.vencedor = lut1

    def luta(self, images:dict):
        if self.vencedor == '':
            while True: 
                print(f"1:{self.lut1.artist}/{self.lut1.name}\n2:{self.lut2.artist}/{self.lut2.name}")
                if images.get(self.lut1.name)==None: 
                    images[self.lut1.name] = getImageAlbum(self.lut1.name, self.lut1.artist)

                if images.get(self.lut2.name)==None: 
                    images[self.lut2.name] = getImageAlbum(self.lut2.name, self.lut2.artist)

                escolha = show_images_with_buttons(
                        self.lut1.name,
                        images[self.lut1.name],
                        self.lut2.name,
                        images[self.lut2.name],
                    )
                if escolha == '1':
                    self.vencedor = self.lut1
                    return
                if escolha == '2':
                    self.vencedor = self.lut2
                    return
        

class Tournament:
    
    images = {}
    lista_batalhas = []
    historico = []
    null = Album(None,None,None,None)
    
    def __init__(self):
        pass

    def gerar_rodada_1(self, numero_batalhas: int, array: list):
        batalhas_rodada : list[Battle] = []
        for i in range(len(array) - numero_batalhas):
            b = Battle(array.pop(0), array.pop(0)) 
            batalhas_rodada.append(b)

        while len(array) != 0:
            b = Battle(array.pop(0), self.null)
            batalhas_rodada.append(b)

        self.lista_batalhas.append(batalhas_rodada)
        return batalhas_rodada

    def gerar_rodada_redonda(self, numero_batalhas: int, array: list):
        batalhas_rodada = []

        for i in range(numero_batalhas):
            b = Battle(array.pop(0), array.pop(0)) 
            batalhas_rodada.append(b)

        self.lista_batalhas.append(batalhas_rodada)
        return batalhas_rodada

    def fazer_rodada(self, array: list[Battle]):
        vencedores = []
        
        for i in array:
            i.luta(self.images)
            vencedores.append(i.vencedor)
        
        return vencedores

    def start(self, lutadores: list[Album]):
        random.shuffle(lutadores)
        log = math.log2(len(lutadores))
        log = int(log // 1)
        
        print(f"\nRodada de {2 ** log}!")
        for x in range(log,-1,-1):
            aux=[]
            for i in range(2**log):
                aux.append("")
                aux.append("")
            self.historico.append(aux)
        self.historico.append(["campeão"])

        #draw_bracket(self.historico)
        contador = 0
        

        batalhas_da_rodada = self.gerar_rodada_1(2 ** log, lutadores)
        aux = []
        for i in batalhas_da_rodada:
            aux.append(i.lut1.name)
            aux.append(i.lut2.name)
        self.historico[contador] = aux
        draw_bracket(self.historico)
        lutadores = self.fazer_rodada(batalhas_da_rodada)
        

        while len(lutadores) != 1:
            print(f"\nRodada de {len(lutadores)//2}!")
            batalhas_da_rodada = self.gerar_rodada_redonda(len(lutadores)//2, lutadores)
            aux = []
            contador += 1
            for i in batalhas_da_rodada:
                aux.append(i.lut1.name)
                aux.append(i.lut2.name)
            self.historico[contador] = aux
            draw_bracket(self.historico)

            lutadores = self.fazer_rodada(batalhas_da_rodada)
        contador+=1
        self.historico[contador] = [lutadores[0].name]
        draw_bracket(self.historico)
        return lutadores[0]

