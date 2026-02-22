import discord
from discord.ext import commands
from pymongo import MongoClient
from dotenv import load_dotenv
import os, re, aiohttp, shutil
from job_scraper import fetch_job_links
from resume_llama import analyze_resume_with_llama
import asyncio
import pdfplumber  
from careermate_mail import automate_mail


load_dotenv()

pending_help_requests = {}
alumni_states = {}

TOKEN = os.getenv("BOT_TOKEN")
MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")
COLLECTION_NAME = os.getenv("COLLECTION_NAME")

GENERAL_CHANNEL_ID = int(os.getenv("GENERAL_CHANNEL_ID"))
STAFF_STU_CHANNEL_ID = int(os.getenv("STAFF_STU_CHANNEL_ID"))
ALUMNI_CHANNEL_ID = int(os.getenv("ALUMNI_CHANNEL_ID"))

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

mongo_client = MongoClient(MONGO_URI)
db = mongo_client[DB_NAME][COLLECTION_NAME]

user_states = {}

# ----------------------------------------------------
# BOT READY
# ----------------------------------------------------
@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")
    automate_mail.setup_mail_bot(bot)

# ----------------------------------------------------
# USER JOINS
# ----------------------------------------------------
@bot.event
async def on_member_join(member):
    channel = bot.get_channel(GENERAL_CHANNEL_ID)
    await channel.send(
        f"👋 Welcome {member.mention}! Please enter your email to get started. (use `!email your_email@example.com`)"
    )

# ----------------------------------------------------
# EMAIL COMMAND
# ----------------------------------------------------
@bot.command()
async def email(ctx, user_email):
    user = db.find_one({"email": user_email})
    if not user:
        await ctx.send("❌ Email not found in our records.")
        return

    role_name = user["role"].lower()
    dept_name = user.get("department", "").upper().strip()
    guild = ctx.guild

    # Assign roles
    await ctx.author.add_roles(discord.utils.get(guild.roles, name=role_name))
    if role_name != "staff" and dept_name:
        await ctx.author.add_roles(discord.utils.get(guild.roles, name=dept_name))

    await ctx.send(f"✅ Roles assigned: {role_name} {dept_name if dept_name else ''}")

    # Student flow
    if role_name == "student":
        staff_stu = bot.get_channel(STAFF_STU_CHANNEL_ID)
        await staff_stu.send(
            f"{ctx.author.mention}, are you looking for an **internship** or a **job**?"
        )
        user_states[ctx.author.id] = {"step": "ask_interest", "email": user_email}

# ----------------------------------------------------
# Async wrapper for resume_llama (sync call)
# ----------------------------------------------------
async def async_analyze_resume(path):
    # 1️⃣ Extract text from PDF correctly using pdfplumber
    text = ""
    try:
        with pdfplumber.open(path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        return f"⚠️ PDF Read Error: {e}"

    if not text.strip():
        return "⚠️ Could not extract text from PDF."

    # 2️⃣ Run LLaMA analysis in executor (non-blocking)
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(None, analyze_resume_with_llama, text)

    return result

# =====================================================
# MAIN MESSAGE HANDLER
# =====================================================
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    allowed_channels = [GENERAL_CHANNEL_ID, STAFF_STU_CHANNEL_ID, ALUMNI_CHANNEL_ID]
    if message.channel.id not in allowed_channels:
        return

    # Ensure bot reacts only for this bot name
    if bot.user.name != "careermate onboard bot":
        return

    # Allow commands
    if message.content.startswith("!"):
        await bot.process_commands(message)
        return

    user_id = message.author.id
    state = user_states.get(user_id)

    # =====================================================
    # 1️⃣ MANUAL REQUEST HANDLING – bypass email verification
    # =====================================================
    if message.channel.id == STAFF_STU_CHANNEL_ID and state is None:
        content = message.content.lower()

        # Manual Internship Request
        if "intern" in content or "internship" in content:
            user_states[user_id] = {"step": "await_domain", "manual": True}
            await message.channel.send("🔍 Please enter your domain of interest (e.g., Web Dev, AI, ML):")
            return

        # Manual Job Request
        if "job" in content or "jobs" in content:
            user_states[user_id] = {"step": "await_resume", "manual": True}
            await message.channel.send("📄 Please upload your resume as a PDF file:")
            return

    # =====================================================
    # 2️⃣ ALUMNI “YES I CAN HELP” LOGIC
    # =====================================================
    if message.channel.id == ALUMNI_CHANNEL_ID and "yes i can help" in message.content.lower():
        pending = pending_help_requests.get(message.channel.id, [])
        if not pending:
            await message.channel.send("⚠️ No matching student requests found.")
            return

        latest_request = pending.pop()
        student_user = await bot.fetch_user(latest_request["student_id"])
        alumni_name = message.author.name

        await student_user.send(
            f"🎉 Good news! Alumni **{alumni_name}** wants to help with **{latest_request['domain']}**."
        )

        alumni_states[message.author.id] = latest_request["student_id"]
        await message.channel.send("📥 Please send more details to forward to the student.")
        return

    # Alumni follow-up
    if message.author.id in alumni_states:
        student_id = alumni_states.pop(message.author.id)
        student_user = await bot.fetch_user(student_id)

        content = f"📩 Message from alumni **{message.author.name}**:\n"
        if message.content:
            content += f"> {message.content}"

        if message.attachments:
            for attachment in message.attachments:
                file = await attachment.to_file()
                await student_user.send(file=file)

        await student_user.send(content + "\n\n📬 You may reply directly to them.")
        await message.channel.send("✅ Forwarded to the student.")
        return

    # =====================================================
    # 3️⃣ EXISTING STUDENT FLOW
    # =====================================================
    if not state:
        return

    step = state["step"]

    # Ask interest
    if step == "ask_interest":
        if "intern" in message.content.lower():
            await message.channel.send("🔍 Enter your domain (e.g., AI, ML, Web Dev):")
            state["step"] = "await_domain"
            return
        elif "job" in message.content.lower():
            await message.channel.send("📄 Upload your resume (PDF):")
            state["step"] = "await_resume"
            return

    # Internship Domain
    elif step == "await_domain":
        domain = message.content.strip()
        state["domain"] = domain

        await message.channel.send(f"🔗 Searching internships for **{domain}**...")
        links = fetch_job_links(domain, is_internship=True)
        await message.channel.send("\n".join(links[:5]) if links else "⚠️ No internships found.")

        email = state.get("email")
        if email:
            await notify_alumni(message, email, domain)
        user_states.pop(user_id)
        return

    # Resume Upload for Job
    elif step == "await_resume":
        if not message.attachments:
            await message.channel.send("❌ Please upload a PDF resume.")
            return

        attachment = message.attachments[0]
        if not attachment.filename.lower().endswith(".pdf"):
            await message.channel.send("❌ Upload must be a PDF.")
            return

        path = f"resumes/{attachment.filename}"
        os.makedirs("resumes", exist_ok=True)
        await attachment.save(path)

        # -----------------------------------------------------
        # LLM Resume Analysis (async)
        # -----------------------------------------------------
        async with message.channel.typing():
            analysis_text = await async_analyze_resume(path)

        if not analysis_text or "⚠️" in analysis_text or "Error" in analysis_text:
            await message.channel.send("⚠️ Could not analyze resume.")
            return

        # Send full analysis result
        await message.channel.send(f"📝 **Resume Analysis:**\n{analysis_text}")

        # Extract job role
        role_match = re.search(r'job roles? suitable[:\-]*\s*(.+)', analysis_text, re.IGNORECASE)
        role = role_match.group(1).split(",")[0].strip() if role_match else "Software Engineer"

        await message.channel.send(f"🔗 Searching jobs for **{role}**...")
        links = fetch_job_links(role, is_internship=False)
        await message.channel.send("\n".join(links[:5]) if links else "⚠️ No jobs found.")

        email = state.get("email")
        if email:
            await notify_alumni(message, email, role)
        user_states.pop(user_id)
        return

# =====================================================
# NOTIFY ALUMNI
# =====================================================
async def notify_alumni(message, student_email, domain):
    student = db.find_one({"email": student_email}) if student_email else None
    alumni_channel = bot.get_channel(ALUMNI_CHANNEL_ID)
    dept = student.get("department") if student else None
    student_name = student.get("name") if student else str(message.author)

    alumni_list = db.find({
        "role": "alumni",
        "department": dept if dept else {"$exists": True},
        "domain": {"$regex": domain, "$options": "i"}
    })

    for alumni in alumni_list:
        await alumni_channel.send(
            f"📢 {alumni['name']} — student {message.author.mention} wants a **{domain}** opportunity."
        )

    pending_help_requests.setdefault(alumni_channel.id, []).append({
        "student_id": message.author.id,
        "student_name": student_name,
        "domain": domain
    })

bot.run(TOKEN)
