import requests
import os
import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send('Olá! Meu Nome é Erick Garcia, Eu amo o aspas e me casaria com ele e o neymar, meu sonho é ser radiante, mas não consigo, atualmente sou Ascendente, e sou fã do neymar')
@bot.command()
async def roll(ctx, dice: str):
    """Rola um dado no formato NdN (ex: 2d6)"""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Formato inválido! Use algo como 2d6')
        return

    results = [random.randint(1, limit) for r in range(rolls)]
    await ctx.send(', '.join(map(str, results)))

@bot.command()
async def heh(ctx, count_heh=5):
    await ctx.send("he" * count_heh)

@bot.command()
async def meme(ctx):
    memes = os.listdir("images")

    raridades = []
    tipos = []

    for meme in memes:
        if "lendario" in meme:
            raridades.append(1)
            tipos.append("lendario")
        elif "epico" in meme:
            raridades.append(3)
            tipos.append("epico")
        elif "raro" in meme:
            raridades.append(6)
            tipos.append("raro")
        else:
            raridades.append(10)
            tipos.append("comum")

    escolha_index = random.choices(range(len(memes)), weights=raridades, k=1)[0]
    img = memes[escolha_index]
    tipo = tipos[escolha_index]

    with open(f'images/{img}', 'rb') as f:
        picture = discord.File(f)

    if tipo == "lendario":
        await ctx.send(" W MEME LENDÁRIO ENCONTRADO!")
    elif tipo == "epico":
        await ctx.send(" MEME ÉPICO SUPER FUNNY!")

    await ctx.send(file=picture)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('duck')
async def duck(ctx):
    '''Uma vez que chamamos o comando duck, o programa chama a função get_duck_image_url '''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

vidro_ideas = [
"Transformar garrafa em luminária",
"Fazer vaso para plantas",
"Criar porta-velas",
"Transformar em copo decorativo",
"Fazer terrário",
"Criar dispenser de sabão",
"Fazer luminária de mesa",
"Criar pote de temperos",
"Fazer lanterna decorativa",
"Criar suporte para pincéis",
"Transformar em garrafa decorativa",
"Fazer aquário pequeno",
"Criar porta algodão",
"Fazer luminária pendente",
"Criar mini estufa",
"Fazer decoração com areia colorida",
"Criar suporte para velas aromáticas",
"Fazer garrafa decorativa pintada",
"Criar vaso suspenso",
"Fazer lampião",
"Criar suporte para escovas",
"Fazer luminária com LED",
"Criar porta incenso",
"Fazer decoração de jardim",
"Criar organizador de escritório",
"Fazer porta moedas",
"Criar decoração com barbante",
"Fazer jarra personalizada",
"Criar porta flores",
"Fazer luminária de parede"
]

metal_ideas = [
"Transformar lata em porta-lápis",
"Fazer luminária com lata",
"Criar vaso de plantas",
"Fazer suporte para celular",
"Criar porta-talheres",
"Fazer carrinho de brinquedo",
"Criar organizador de mesa",
"Fazer sino de vento",
"Criar lanterna com lata",
"Fazer robô decorativo",
"Criar porta velas",
"Fazer luminária perfurada",
"Criar suporte para ferramentas",
"Fazer mini fogareiro",
"Criar porta moedas",
"Fazer decoração industrial",
"Criar suporte de velas",
"Fazer brinquedo reciclado",
"Criar organizador de cozinha",
"Fazer sino decorativo",
"Criar suporte para plantas",
"Fazer luminária LED",
"Criar escultura de metal",
"Fazer porta escovas",
"Criar decoração de parede",
"Fazer mini cofre",
"Criar suporte para chaves",
"Fazer carrinho decorativo",
"Criar porta guardanapo",
"Fazer suporte para canetas"
]

papel_ideas = [
"Fazer papel reciclado artesanal",
"Criar origami decorativo",
"Fazer caderno reciclado",
"Criar papel machê",
"Fazer porta lápis de papelão",
"Criar organizador de gaveta",
"Fazer caixa de presente",
"Criar marcadores de livro",
"Fazer decoração de parede",
"Criar moldura de foto",
"Fazer porta retrato",
"Criar brinquedos de papelão",
"Fazer máscara de papel machê",
"Criar porta moedas",
"Fazer mini estante de papelão",
"Criar calendário artesanal",
"Fazer caixa organizadora",
"Criar luminária de papel",
"Fazer suporte para celular",
"Criar decoração de festa",
"Fazer letras decorativas",
"Criar porta cartas",
"Fazer suporte de notebook",
"Criar organizador de cabos",
"Fazer bandeja de papelão",
"Criar suporte para livros",
"Fazer decoração geométrica",
"Criar painel decorativo",
"Fazer quadro artístico",
"Criar mini cidade de papelão"
]

plastico_ideas = [
"Transformar garrafa PET em vaso",
"Fazer porta lápis",
"Criar regador de plantas",
"Fazer luminária PET",
"Criar brinquedo reciclado",
"Fazer organizador de mesa",
"Criar comedouro de pássaros",
"Fazer mini estufa",
"Criar porta moedas",
"Fazer jardim vertical",
"Criar porta escovas",
"Fazer luminária decorativa",
"Criar funil reciclado",
"Fazer porta sabão",
"Criar suporte para celular",
"Fazer vaso suspenso",
"Criar organizador de gaveta",
"Fazer porta temperos",
"Criar brinquedo para gatos",
"Fazer lanterna PET",
"Criar regador automático",
"Fazer suporte para plantas",
"Criar porta talheres",
"Fazer caixa organizadora",
"Criar suporte para cabos",
"Fazer porta velas",
"Criar decoração de jardim",
"Fazer armadilha de insetos",
"Criar mini barco de brinquedo",
"Fazer organizador de banheiro"
]

@bot.command()
async def recycle(ctx):

    materiais = "Vridro, Metal, Papel ou Plástico"

    await ctx.send(f"kual material você quer reciclar?\nEscolha: **{materiais}**")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        msg = await bot.wait_for("message", check=check, timeout=30)
        escolha = msg.content.lower()

        if escolha == "vidro":
            idea = random.choice(vidro_ideas)

        elif escolha == "metal":
            idea = random.choice(metal_ideas)

        elif escolha == "papel":
            idea = random.choice(papel_ideas)

        elif escolha == "plástico" or escolha == "plastico":
            idea = random.choice(plastico_ideas)

        else:
            await ctx.send("Material inválido, você não sabe ler animal?.")
            return

        await ctx.send(f"Ideia de reciclagem com {escolha}:\n{idea}")

    except:
        await ctx.send("Tempo esgotado, que pena.")

bot.run("")
