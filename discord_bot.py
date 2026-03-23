import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import csv
import asyncio
from datetime import datetime, timezone
import write_csv_mostplayers as wc
import write_csv_mostsales as ws

scrape_steamdb = wc.ScrapeSteamDB()
scrape_steamdb_sales = ws.ScrapeSteamDB()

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

def load_top_sales(limit=5):
    try:
        with open('steamdbsales.csv', encoding='utf-8', newline='') as file:
            reader = csv.DictReader(file)
            lines = [
                f"{i+1}. {(row.get('Name') or row.get('name') or 'Unknown title').strip()} - {(row.get('Sales') or row.get('sales') or 'N/A').strip()}"
                for i, row in enumerate(reader)
                if i < limit
            ]
        return '\n'.join(lines) if lines else 'No SteamDB sales rows found.'
    except FileNotFoundError:
        return 'steamdbsales.csv not found.'

# View class for the button interaction
class SteamDBView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    async def _set_buttons_enabled(self, interaction: discord.Interaction, enabled: bool):
        for child in self.children:
            if isinstance(child, discord.ui.Button):
                child.disabled = not enabled
        if interaction.message:
            await interaction.message.edit(view=self)

    @discord.ui.button(label='View Top 5 Games', style=discord.ButtonStyle.primary)
    async def show_games(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer(thinking=True, ephemeral=True)
        try:
            await self._set_buttons_enabled(interaction, enabled=False)
            await asyncio.to_thread(scrape_steamdb.write_csv_from_steamdb)
            games = load_top_games(limit=5)
            details_embed = discord.Embed(
                title='Top 5 SteamDB Games',
                description=games,
                color=discord.Color.blurple(),
                timestamp=datetime.now(timezone.utc),
            )
            details_embed.set_footer(text='Live snapshot from steamdb.csv')
            await interaction.followup.send(embed=details_embed, ephemeral=True)
        finally:
            await self._set_buttons_enabled(interaction, enabled=True)

    @discord.ui.button(label='View Top 5 Sales', style=discord.ButtonStyle.success)
    async def show_sales(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer(thinking=True, ephemeral=True)
        try:
            await self._set_buttons_enabled(interaction, enabled=False)
            await asyncio.to_thread(scrape_steamdb_sales.write_csv_from_steamdb)
            sales = load_top_sales(limit=5)
            sales_embed = discord.Embed(
                title='Top 5 SteamDB Sales',
                description=sales,
                color=discord.Color.green(),
                timestamp=datetime.now(timezone.utc),
            )
            sales_embed.set_footer(text='Live snapshot from steamdbsales.csv')
            await interaction.followup.send(embed=sales_embed, ephemeral=True)
        finally:
            await self._set_buttons_enabled(interaction, enabled=True)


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
        try:
            await message.delete()
        except (discord.Forbidden, discord.NotFound, discord.HTTPException):
            # Continue even if the bot can't delete the user's message.
            pass
        embed = discord.Embed(
            title='SteamDB Snapshot',
            description='Choose a button below to view private Top 5 lists.',
            color=discord.Color.blue(),
            timestamp=datetime.now(timezone.utc),
        )
        embed.add_field(name='What you get', value='Top players and top sales snapshots', inline=False)
        embed.set_footer(text='Command: !SteamDB')
        await message.channel.send(embed=embed, view=SteamDBView())
bot.run(token)

