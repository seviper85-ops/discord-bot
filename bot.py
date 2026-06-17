import discord

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print("Bot is online")

@client.event
async def on_member_join(member):
    channel = client.get_channel(1516897691169198304)

    if channel:
        await channel.send(f"👋 Welcome {member.mention}!")

client.run("MTUxNjkwOTkyODk0NDc2NzEyNw.G2PxOO.SB1ITwc9Cro488lMKTdiDayuMRf5dEQHVdkJ3s")