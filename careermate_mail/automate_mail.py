import discord
from discord.ext import commands, tasks
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import os
import json
from datetime import datetime, timedelta
import google.generativeai as genai
from pymongo import MongoClient

# === Load Environment Variables ===
load_dotenv()
EMAIL_SENDER = os.getenv("EMAIL_SENDER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
DISCORD_BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN")
DISCORD_INVITE_LINK = os.getenv("DISCORD_INVITE_LINK")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MONGODB_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME", "careermate")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "students")

# === Google Gemini Configuration ===
genai.configure(api_key=GEMINI_API_KEY)

# === MongoDB Connection ===
try:
    mongo_client = MongoClient(MONGODB_URI)
    db = mongo_client[DB_NAME]
    students_collection = db[COLLECTION_NAME]
    print("✅ Connected to MongoDB successfully!")
except Exception as e:
    print(f"❌ Failed to connect to MongoDB: {e}")
    mongo_client = None

# === Load Students from MongoDB ===
def load_students():
    if mongo_client:
        try:
            students = list(students_collection.find({}, {"_id": 0}))
            return students
        except Exception as e:
            print(f"❌ Error loading students from MongoDB: {e}")
            return []
    return []

# === Load and Save Status ===
def load_status():
    if mongo_client:
        try:
            status_collection = db["invite_status"]
            status_docs = list(status_collection.find({}, {"_id": 0}))
            status = {}
            for doc in status_docs:
                if "email" in doc:
                    email = doc.pop("email")
                    status[email] = doc
            return status
        except Exception as e:
            print(f"❌ Error loading status from MongoDB: {e}")
            return {}
    return {}

def save_status(data):
    if mongo_client:
        try:
            status_collection = db["invite_status"]
            for email, status_data in data.items():
                status_collection.update_one(
                    {"email": email},
                    {"$set": {**status_data, "email": email}},
                    upsert=True
                )
        except Exception as e:
            print(f"❌ Error saving status to MongoDB: {e}")

students = load_students()
invite_status = load_status()

# Filter out students without email
students = [s for s in students if s.get('email')]

# === Email Sending ===
def send_email(student, type="invite"):
    email = student['email']
    name = student['name']
    role = student.get('role', 'student').lower()
    department = student.get('department') or student.get('domain', 'N/A')

    subject = "🎓 You're Invited to CareerMate Community!" if type == "invite" else "⏰ Reminder: Join Our Discord!"
    if type == "invite":
        body = f"""Hi {name},\n\nYou are invited to join our official CareerMate Discord community! 🚀\n\n🔗 Join here: {DISCORD_INVITE_LINK}\n\nDepartment: {department}\nBatch: {student.get('batch', 'N/A')}\n\nCheers,  \nCareerMate Team 💼"""
    else:
        body = f"""Hi {name},\n\n📢 Just a quick reminder to join our CareerMate Discord if you haven't yet! 💬  \nWe'd love to see you there! 🎉\n\n🔗 Join here: {DISCORD_INVITE_LINK}\n\nCheers,  \nCareerMate Team 💼"""

    msg = MIMEMultipart()
    msg['From'] = EMAIL_SENDER
    msg['To'] = email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()

        invite_status[email] = invite_status.get(email, {"joined": False})
        invite_status[email]['last_sent'] = str(datetime.now())
        save_status(invite_status)

        print(f"✅ {type.capitalize()} email sent to {email}")
    except Exception as e:
        print(f"❌ Error sending {type} email to {email}: {e}")

# === Send Initial Invites Only If Never Sent ===
print("📤 Sending initial invites...")
for student in students:
    email = student['email']
    status = invite_status.get(email)
    if not status:
        send_email(student, type="invite")

# === Discord Bot Setup ===
intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"🤖 Bot is ready: {bot.user}")
    reminder_loop.start()

@bot.event
async def on_member_join(member):
    for student in students:
        if student['name'].split()[0].lower() in member.name.lower():
            email = student['email']
            invite_status[email] = invite_status.get(email, {})
            invite_status[email]['joined'] = True
            save_status(invite_status)
            break
    try:
        await member.send(f"🎉 Welcome to CareerMate Community, {member.name}! We're glad to have you here! ✨")
        print(f"👋 Welcome message sent to {member.name}")
    except:
        print(f"⚠️ Could not send welcome message to {member.name}")

# === Reminder Loop with Role-Based Timing ===
@tasks.loop(minutes=10)
async def reminder_loop():
    print("🔄 Checking reminder conditions...")
    now = datetime.now()

    for student in students:
        email = student['email']
        role = student.get('role', 'student').lower()
        status = invite_status.get(email, {})

        if status.get('joined'):
            continue

        last_sent_str = status.get('last_sent')
        last_sent = datetime.fromisoformat(last_sent_str) if last_sent_str else datetime.min

        # Role-based reminder frequency
        required_delta = timedelta(days=1) if role == "student" else timedelta(days=2) if role == "staff" else timedelta(days=2)

        if now - last_sent >= required_delta:
            send_email(student, type="reminder")

# === Stop Reminder Command ===
@bot.command(name="stop_reminder")
async def stop_reminder(ctx):
    if reminder_loop.is_running():
        reminder_loop.stop()
        await ctx.send("🛑 Reminder loop has been stopped.")
    else:
        await ctx.send("ℹ️ Reminder loop is not running.")

# === Gemini AI Query Feature ===
@bot.command(name="query")
async def query_response(ctx, *, question):
    try:
        model = genai.GenerativeModel("gemini-pro")
        response = model.generate_content(question)
        await ctx.send(response.text[:2000])  # Discord message limit
    except Exception as e:
        await ctx.send("❌ Sorry, I couldn't process your question right now.")
        print(f"Error from Gemini: {e}")

# === Run Bot ===
def setup_mail_bot(existing_bot):
    global bot
    bot = existing_bot

    if not reminder_loop.is_running():
        reminder_loop.start()

