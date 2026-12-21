import os
import discord
from discord import app_commands

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("GUILD_ID")

if not TOKEN:
    raise RuntimeError("Saknar DISCORD_TOKEN i miljövariablerna.")


class MyBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        if GUILD_ID:
            guild = discord.Object(id=int(GUILD_ID))
            self.tree.copy_global_to(guild=guild)
            await self.tree.sync(guild=guild)
            print(f"Synkade kommandon till testserver {GUILD_ID}.")
        else:
            await self.tree.sync()
            print("Synkade kommandon globalt.")


client = MyBot()


@client.tree.command(name="ping", description="Svarar med Pong!")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong!")


@client.tree.command(name="hashem", description="Shema Jisrael")
async def hashem(interaction: discord.Interaction):
    await interaction.response.send_message("שְׁמַע יִשְׂרָאֵל ה׳ אֱלֹהֵינוּ ה׳ אֶחָד")


@client.event
async def on_ready():
    print(f"Inloggad som {client.user}")


client.run(TOKEN)