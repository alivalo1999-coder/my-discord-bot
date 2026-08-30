import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True
intents.voice_states = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"البوت اشتغل بنجاح: {bot.user.name}")

@bot.command()
async def muteall(ctx):
    if ctx.author.voice and ctx.author.voice.channel:
        voice_channel = ctx.author.voice.channel
        count = 0
        for member in voice_channel.members:
            try:
                await member.edit(mute=True)
                count += 1
            except:
                pass
        await ctx.send(f"تم إعطاء ميوت لـ {count} أشخاص في الروم.")
    else:
        await ctx.send("ادخل روم صوتية أولاً!")

bot.run("MTU0MzQ2Mjk1MTU4NTk4MDU0OA.Gjc5LH.AVZH41-aQadMa1GzhACCBZxIttPyUuH-S9cz_Y")