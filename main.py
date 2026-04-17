import discord
import csv
import os
from dotenv import load_dotenv
from discord.ext import commands

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

if not os.path.exists('output'):
    os.makedirs('output')

intents = discord.Intents.default()
intents.message_content = True 

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"--- System Online: {bot.user.name} ---")

@bot.command()
async def scrape_vinny_legacy(ctx):
    """
    Command: !scrape_vinny_legacy
    Scrapes EVERY message by Vinny#3739 from the start of the channel.
    """
    target_user = "Vinny#3739"
    await ctx.send(f"🕰️ Beginning deep archive search for **{target_user}** in #{ctx.channel.name}. This may take a while...")
    
    filename = f"legacy_{ctx.channel.name}_{target_user.replace('#', '_')}.csv"
    filepath = os.path.join('output', filename)
    
    try:
        with open(filepath, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Timestamp', 'Message_ID', 'Content'])

            found_count = 0
            total_scanned = 0
            
            # limit=None tells the bot to keep going until it hits the first message
            # oldest_first=True ensures we go from the start of the server forward
            async for message in ctx.channel.history(limit=None, oldest_first=True):
                total_scanned += 1
                
                # Filter for Vinny#3739
                if str(message.author) == target_user:
                    writer.writerow([message.created_at, message.id, message.content])
                    found_count += 1
                
                # Progress update in terminal every 500 messages
                if total_scanned % 500 == 0:
                    print(f"Status: Scanned {total_scanned} total messages... Found {found_count} from Vinny.")

        await ctx.send(f"✅ Archive Complete! Found {found_count} messages from {target_user} out of {total_scanned} scanned. Data saved to `output/{filename}`.")
        print(f"Final Report: {found_count} messages saved.")

    except Exception as e:
        await ctx.send(f"❌ Critical Error: {e}")
        print(f"Error: {e}")

if TOKEN:
    bot.run(TOKEN)