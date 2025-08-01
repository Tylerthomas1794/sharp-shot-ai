import os
import discord
from discord.ext import commands
import openai

DISCORD_BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

openai.api_key = OPENAI_API_KEY

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="/", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ SharpShot AI is online as {bot.user}")

@bot.command()
async def askai(ctx, *, question: str):
    await ctx.send("Thinking... 🤔")
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are SharpShot AI — a smart, chill sports betting analyst that gives sharp takes with honest reasoning."},
                {"role": "user", "content": question}
            ]
        )
        answer = response['choices'][0]['message']['content']
        await ctx.send(answer)
    except Exception as e:
        await ctx.send(f"Error: {str(e)}")

@bot.command()
async def bankroll(ctx):
    await ctx.send("💰 Your demo bankroll: $1,000\nTry /bet to place a test wager!")

@bot.command()
async def bet(ctx, *, details: str):
    await ctx.send(f"✅ Demo Bet Placed: {details}\nStay sharp! 🧠🔥")

@bot.command()
async def pick(ctx):
    await ctx.send("🔮 Free prop pick: Shohei Ohtani HR + Team Total Over 4.5 (+450)")

bot.run(DISCORD_BOT_TOKEN)