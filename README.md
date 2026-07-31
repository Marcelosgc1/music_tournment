## Como faço pra rodar?

[Usar esse site](https://lastfm.ghan.nl/export/) para conseguir os arquivos CSV do last FM

pôr em seguida na pasta users/

```
python3 -m venv .venv/
source .venv/bin/activate
pip install -r requirements.txt
python3.12 main.py
```

ps: talvez vc tenha algum problema com o TK eu tive uns bo mas consegui resolver. Eu quero trocar essa interface dps.

## Exemplo de uso

```python3.12 main.py --users Usuario1.csv --scrob 32```

Aí ele só vai usar o usuário 1 e certo album só poderá participar do torneio se tiver no mínimo 32 reproduções (o default é 50) 

## Outros assuntos

Sobre a capa dos albuns: Não consegui ainda a melhor forma de fazer, to usando a API do itunes pra pegar as capas que é uma das mais simples e é bem rápida, 90% das vezes ele acerta mas pra bandas menos conhecidas geralmente erra, provavelmente só de eu mexer na querry melhora farei isso em breve!!

O que fazer: 
- provavelemente uma forma de navegar de volta pra tela do mata-mata e poder refazer alguma das batalhas caso tenha havido missclick por exemplo
- Ter outra forma de validar albuns repetidos, no momento tá hardcoded alguns albuns que eu tive esse problema.

