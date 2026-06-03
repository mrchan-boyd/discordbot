# bot.py
import os
import random
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
bot = commands.Bot(command_prefix='!', intents=discord.Intents.all())



@bot.command(name='99')
async def nine_nine(ctx):
  brooklyn_99_quotes = [
      'I\'m the human form of the 💯 emoji.',
      'Bingpot!',
      ('Cool. Cool cool cool cool cool cool cool, '
       'no doubt no doubt no doubt no doubt.'),
  ]

  response = random.choice(brooklyn_99_quotes)
  await ctx.send(response)


@bot.command(name='roll', help='Simulates rolling dice.')
async def roll(ctx, *args):
  if len(args) == 0:
    await ctx.send('Rolling a 6-sided die...')
    await ctx.send(random.choice(range(1,7)))
  elif len(args) == 1:
    await ctx.send(f'Rolling a {args[0]}-sided die...')
    await ctx.send(random.choice(range(1,int(args[0])+1)))
  else:
    await ctx.send(f'Rolling {args[0]} {args[1]}-sided dice...')
    number_of_dice = int(args[0])
    number_of_sides = int(args[1])

    dice = [
      str(random.choice(range(1, number_of_sides + 1)))
      for _ in range(number_of_dice)
    ]
    await ctx.send(', '.join(dice))
  
  
  
  


@bot.command(name='rps', help='Play rock paper scissors')
async def rps(ctx):
  rpsGame = ['rock', 'paper', 'scissors']
  await ctx.send(f"Rock, paper, or scissors? Choose wisely...")

  def check(msg):
    return msg.author == ctx.author and msg.channel == ctx.channel

  while True:
    user_choice = (await bot.wait_for('message', check=check)).content
    if user_choice in rpsGame:
      break
    else:
      await ctx.send("That's not a valid choice. Please try again.")
  comp_choice = random.choice(rpsGame)
  
  await (ctx.send(f"I chose {comp_choice}"))
  if (user_choice == 'rock' and comp_choice == 'scissors') or (
      user_choice == 'scissors' and comp_choice
      == 'paper') or user_choice == 'paper' and comp_choice == 'rock':
    await (ctx.send(f"{user_choice} beats {comp_choice}. You Win!"))
  elif (user_choice == comp_choice):
      await(ctx.send("It's a draw!"))
  else:
    await (ctx.send(f"{comp_choice} beats {user_choice}. You lose!"))



@bot.command(name='joke')
async def joke(ctx):
  jokeFile = open("lines.txt","r")
  jokeList = jokeFile.read().splitlines()
  r = random.randint(0,len(jokeList)-1)
  await ctx.send(jokeList[r])
  jokeFile.close()

bot.run(TOKEN)
