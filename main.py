import discord
import requests
from discord.ext import commands
from config.secret import TOKEN
import base64
import io

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Bot jako {bot.user}')

# TERAZ: MINECRAFT API

@bot.command()
async def losowanie(ctx):
    ideas = []
    await ctx.send()


import discord
import requests
from discord.ext import commands
from config.secret import TOKEN
import base64
import io

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Bot jako {bot.user}')

@bot.command()
async def losowanie(ctx):
    ideas = []
    await ctx.send()

@bot.command()
async def serwer(ctx, serwer='hypixel.net'):
    response = requests.get(f'https://api.mcsrvstat.us/3/{serwer}')
    data = response.json()

    if data['online'] == True:
        icon_base64 = data['icon'].split(',')[1]
        icon_bytes = base64.b64decode(icon_base64)
        icon_stream = io.BytesIO(icon_bytes)
        file = discord.File(icon_stream, filename='server_icon.png')
        embed = discord.Embed(
            title=f'**{serwer}**',
            description=f"**Graczy w tym momencie na serwerze jest:** {data['players']['online']}/{data['players']['max']}\n**Opis serwera:** {data['motd']['clean']}\n**Wersja: {data['version']}**",
            color=discord.Color.green(),
        )
        embed.set_author(name=serwer, icon_url='attachment://server_icon.png')
        
        await ctx.send(embed=embed, file=file)
    elif data['online'] == False:
        embed = discord.Embed(
            title=f'**{serwer}**',
            description=f'**{serwer} Jest w tym momencie offline**',
            color=discord.Color.red(),
        )
        await ctx.send(embed=embed)
    else:
        await ctx.send("Wystąpił nieoczekiwany błąd, spróbuj ponownie później")

bot.run(TOKEN)
