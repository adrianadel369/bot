from bot_logic import genpass
import discord
from discord.ext import commands
# from nama_file import nama_variabel
from settings import setting

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')
@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')
@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)
@bot.command()
async def pass_gen(ctx,pass_length:int):
    await ctx.send(genpass(pass_length))

# diganti paramter token dari "YOUR TOKEN" -> settings['TOKEN"]
# settings = {
#     'TOKEN' : "MTQ5OTk4MDEwOD"
# }
bot.run(setting["TOKEN"])