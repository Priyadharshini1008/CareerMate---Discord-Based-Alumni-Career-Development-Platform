"""
Discord bot: alumni-info bot
An intelligent RAG-powered assistant for answering alumni questions
Only responds in #alumni-info channel
"""
import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
from database import MongoDBHandler
from rag import RAGHandler
import logging

# Load environment variables
load_dotenv()

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize bot
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

# Global handlers
db_handler = None
rag_handler = None

# Target channel
ALUMNI_INFO_CHANNEL = "alumni-info"
ALUMNI_INFO_CHANNEL_ID = int(os.getenv("ALUMNI_INFO_CHANNEL_ID", "0"))


@bot.event
async def on_ready():
    """Bot startup event"""
    global db_handler, rag_handler
    
    print(f"\n{'='*60}")
    print(f"✓ Bot logged in as: {bot.user}")
    print(f"{'='*60}\n")
    
    # Initialize database and RAG handlers
    try:
        mongodb_uri = os.getenv("MONGODB_URI")
        db_name = os.getenv("MONGODB_DB_NAME", "alumni_db")
        collection_name = os.getenv("MONGODB_COLLECTION_NAME", "alumni")
        
        db_handler = MongoDBHandler(mongodb_uri, db_name, collection_name)
        rag_handler = RAGHandler(db_handler)
        print(f"✓ RAG Handler initialized")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
    
    # Set bot status
    await bot.change_presence(activity=discord.Activity(
        type=discord.ActivityType.watching,
        name="alumni queries in #alumni-info"
    ))


@bot.event
async def on_message(message):
    """Handle incoming messages"""
    # Ignore ALL bot messages (including other bots)
    if message.author.bot:
        return
    
    # Process commands first (messages starting with !)
    if message.content.startswith("!"):
        await bot.process_commands(message)
        return
    
    # Only respond to natural language in #alumni-info channel
    if message.channel.id != ALUMNI_INFO_CHANNEL_ID and message.channel.name != ALUMNI_INFO_CHANNEL:
        return
    
    # Process natural language queries
    if not rag_handler or not db_handler:
        try:
            await message.reply("❌ Bot is still initializing. Please try again in a moment.")
        except Exception:
            pass  # Silently ignore if message fails to send
        return
    
    try:
        # Show typing indicator
        async with message.channel.typing():
            # Search using RAG
            results = rag_handler.search_alumni(message.content)
            
            # Format and send response
            response = rag_handler.format_alumni_response(results)
            
            # Split response if too long (Discord 2000 char limit)
            if len(response) > 2000:
                chunks = [response[i:i+1990] for i in range(0, len(response), 1990)]
                for chunk in chunks:
                    try:
                        await message.reply(chunk)
                    except Exception as chunk_error:
                        logger.error(f"Failed to send chunk: {chunk_error}")
                        break
            else:
                await message.reply(response)
    
    except Exception as e:
        logger.error(f"Error processing query: {type(e).__name__}: {e}")
        # Don't try to send error message on connection failures
        if "Server disconnected" not in str(e) and "Session is closed" not in str(e):
            try:
                await message.reply(f"❌ Error: Unable to process query")
            except Exception:
                pass  # Silently ignore if error message fails


@bot.command(name="help", help="Show available commands")
async def help_command(ctx):
    """Show help information"""
    if ctx.channel.name != ALUMNI_INFO_CHANNEL:
        await ctx.send(f"❌ This command only works in #{ALUMNI_INFO_CHANNEL}")
        return
    
    help_text = """```
╔═══════════════════════════════════════════════════════════╗
║           alumni-info bot - Help                          ║
╚═══════════════════════════════════════════════════════════╝

Just ask natural language questions about alumni:

📌 EXAMPLES:

1. "List alumni from the CSE department."
2. "Show alumni from batch 2025."
3. "Who are the alumni working in Zoho or TCS?"
4. "Give alumni who are AI Engineers."
5. "Give official email of Subasri B."
6. "Show all data scientists."
7. "List alumni from ECE batch 2024."

✨ Features:
• Understands natural language questions
• Searches by department, batch, company, domain
• Finds alumni by name or email
• Returns clean, structured results

📝 Note: This bot only works in #alumni-info channel.
────────────────────────────────────────────────────────────
```"""
    await ctx.send(help_text)


@bot.command(name="status", help="Check bot status")
async def status_command(ctx):
    """Check bot and database status"""
    if ctx.channel.name != ALUMNI_INFO_CHANNEL:
        await ctx.send(f"❌ This command only works in #{ALUMNI_INFO_CHANNEL}")
        return
    
    try:
        if db_handler and rag_handler:
            all_alumni = db_handler.get_all_alumni()
            await ctx.send(f"""```
✓ Bot Status: Online
✓ Database: Connected
✓ Alumni Records: {len(all_alumni)}
✓ RAG Handler: Ready
```""")
        else:
            await ctx.send("❌ Bot is not fully initialized yet.")
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")


def main():
    """Main entry point"""
    token = os.getenv("DISCORD_TOKEN")
    
    if not token:
        logger.error("❌ DISCORD_TOKEN not found in .env file")
        return
    
    try:
        bot.run(token)
    except Exception as e:
        logger.error(f"❌ Bot failed to start: {e}")


if __name__ == "__main__":
    main()
