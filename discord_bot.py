import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import csv
import asyncio
from datetime import datetime, timezone
import writecsv as wc

scrape_steamdb = wc.ScrapeSteamDB()

def load_top_games(limit=5):
    try:
        with open('steamdb.csv', encoding='utf-8', newline='') as file:
            reader = csv.DictReader(file)
            lines = [
                f"{i+1}. {(row.get('name') or 'Unknown title').strip()} - {(row.get('player') or 'N/A').strip()} players"
                for i, row in enumerate(reader)
                if i < limit
            ]
        return '\n'.join(lines) if lines else 'No SteamDB rows found.'
    except FileNotFoundError:
        return 'steamdb.csv not found.'
class SteamDBView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label='View Top 5 Games', style=discord.ButtonStyle.primary)
    async def show_games(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer(thinking=True, ephemeral=False)
        await asyncio.to_thread(scrape_steamdb.write_csv_from_steamdb)
        games = load_top_games(limit=5)
        details_embed = discord.Embed(
            title='Top 5 SteamDB Games',
            description=games,
            color=discord.Color.blurple(),
            timestamp=datetime.now(timezone.utc),
        )
        details_embed.set_footer(text='Live snapshot from steamdb.csv')
        await interaction.followup.send(embed=details_embed, ephemeral=False)


load_dotenv()
token = os.getenv('token')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if message.content.startswith('steam') or message.content.startswith('!steam'):
        embed = discord.Embed(
            title='SteamDB Snapshot',
            description='Press the button below to open a styled, private Top 5 list.',
            color=discord.Color.blue(),
            timestamp=datetime.now(timezone.utc),
        )
        embed.add_field(name='What you get', value='Ranked list with current player counts', inline=False)
        embed.set_footer(text='Command: !SteamDB')
        await message.channel.send(embed=embed, view=SteamDBView())
bot.run(token)

