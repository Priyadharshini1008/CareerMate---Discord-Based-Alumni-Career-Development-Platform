# CareerMate - Discord-Based Alumni & Career Development Network

CareerMate is an intelligent Discord-integrated platform that connects students with alumni and provides AI-powered career development tools. It combines LLM capabilities (Llama3, OpenAI, Google Gemini) with automatic role assignment, job scraping, resume analysis, and an interactive alumni network database.

## 🎯 Project Overview

CareerMate is a comprehensive career development and alumni networking solution that:

### For Students
- **AI Career Guidance**: Personalized career roadmaps using advanced LLMs
- **Resume Analysis**: AI-powered resume review and improvement suggestions
- **Job & Internship Discovery**: Automated role-based job scraping and recommendations
- **Alumni Mentorship**: Connect with department alumni for guidance and networking
- **Company Research**: Get detailed insights about companies and industry trends

### For Alumni
- **Alumni Directory**: Searchable alumni database with company, department, and contact info
- **Networking Hub**: Easy communication channel to help current students
- **Career Showcase**: Share your career journey and experiences

### For Institution
- **Automated Engagement**: Email automation for student outreach
- **Alumni Database Management**: MongoDB-powered alumni records
- **Department Organization**: Automatic role-based categorization (IT Dept, AIDS Dept, etc.)

## 📋 Key Features

### 🤖 AI-Powered Chatbot Engine (LangGraph)
- **Career Roadmap Agent**: Generates personalized career development paths based on interests and market trends
- **Resume Analysis Agent**: Analyzes resumes and provides actionable improvement suggestions
- **Job Trends Agent**: Provides real-time job market analysis and trending skills in various domains
- **Company Insights Agent**: Delivers detailed company research, culture, and career opportunities
- **Intent Router**: Automatically classifies user queries and routes to appropriate agent

### 🎓 Discord Alumni Connect System
- **Automatic Role Assignment**: Students join and receive roles (e.g., IT Dept Student, AIDS Dept Alumni, Staff)
- **Interactive Questionnaire**: For students - automatically asks:
  - Preferred opportunity type: Job or Internship
  - Technical domain/role of interest
- **Department-based Mentorship**: Automatically connects students with alumni from their department
- **Alumni Directory Search**: Chatbot interface to search alumni by:
  - Department
  - Company
  - Contact information
  - Job role

### 💼 Smart Job Discovery System
- **Web Scraping Integration**: Automatically scrapes job listings based on student preferences
- **Role-Based Filtering**: Filters jobs matching student's selected domain/role
- **Direct Job Links**: Provides verified job application links
- **Internship vs Job Distinction**: Separates internship and full-time opportunities

### 📱 Discord Features
- **Private Threading**: Maintains user privacy with private channels
- **Asynchronous Handling**: Fast, non-blocking command processing
- **File Upload Support**: Resume submission for immediate analysis
- **Rich Embeds**: Beautiful formatted messages for better UX
- **Role-Based Permissions**: Different access levels for students, alumni, and staff

### 📊 Alumni Network Database
- **MongoDB Integration**: Persistent storage of alumni profiles
- **RAG Architecture**: Intelligent retrieval-augmented generation for alumni queries
- **Searchable Profiles**: Alumni information indexed by department, company, skills
- **Direct Contact Info**: Safe display of contact information for networking

### 📧 Email Automation
- **Bulk Notifications**: Send updates to students via integrated Gmail automation
- **Personalized Campaigns**: Targeted emails based on department and interests
- **AI-Generated Content**: Google Gemini integration for dynamic email templates

## 🛠️ Technology Stack

### AI & LLM
- **LangGraph**: Multi-agent orchestration framework for complex workflows
- **Llama3**: Local language model via Ollama (privacy-first approach)
- **OpenAI GPT**: Advanced language understanding and generation
- **Google Gemini**: Generative AI for email content and responses
- **LangChain**: LLM application framework

### Backend Framework
- **Python 3.8+**: Core language
- **Discord.py**: Python Discord bot framework
- **Discord.js**: Node.js Discord integration for complementary services

### Database & Search
- **MongoDB**: Document database for alumni, students, and records
- **PyMongo**: MongoDB Python driver
- **FAISS**: Vector similarity search for RAG (Retrieval-Augmented Generation)

### External APIs & Services
- **JSearch API**: Real-time job listings and opportunities
- **OpenAI API**: Advanced language processing
- **Google Generative AI**: Gemini models for content generation
- **SMTP/Gmail**: Email automation and bulk notifications
- **Ollama**: Local inference for Llama3 model (privacy-first)

### Utilities & Libraries
- **python-dotenv**: Environment variable management
- **pdfplumber**: PDF parsing for resume analysis
- **Requests/aiohttp**: HTTP requests and async operations
- **aiohttp**: Asynchronous HTTP client
- **google-generativeai**: Google Gemini SDK

## 📁 Project Structure

```
careermate/
├── alumni_bot/                 # RAG-powered alumni network chatbot
│   ├── bot.py                 # Alumni Discord bot entry point
│   ├── database.py            # MongoDB alumni database operations
│   ├── rag.py                 # Retrieval-Augmented Generation for alumni search
│   ├── test_setup.py          # Environment and setup verification
│   └── requirements.txt       # Alumni bot dependencies
│
├── backend/                    # Core AI agent system
│   ├── config.py              # Prompts and system configurations
│   ├── llama3_wrapper.py      # Ollama/Llama3 model wrapper
│   └── agents/                # LangGraph-based specialized agents
│       ├── basic_agent.py          # Main intent classifier & router
│       ├── resume_agent.py         # Resume analysis & improvement
│       ├── career_roadmap.py       # Career path generation
│       ├── job_trends.py           # Job market & trends analysis
│       └── company_agent.py        # Company research & insights
│
├── careermate_mail/           # Email automation system
│   ├── automate_mail.py       # Email scheduling & bulk sending
│   ├── students.json          # Student contact database
│   └── Data/
│       └── current_ai_tech.txt # Email templates and content
│
├── userathentication/         # Authentication & security
│   └── index.js               # Discord member verification
│
├── job_bot.py                 # Main job discovery & matching bot
├── job_scraper.py             # Web scraping job listings
├── resume_llama.py            # Resume analysis integration
├── bot.js                     # Node.js Discord bot (complementary)
├── run.py                     # Agent system CLI entry point
├── run_all.bat                # Windows batch automation script
├── package.json               # Node.js dependencies
├── requirements.txt           # Python dependencies (root level)
├── .env.example               # Example environment variables
└── .gitignore                 # Git ignore rules
```

## 📦 Dependencies

All Python dependencies are listed in `requirements.txt` at the root level. Key packages include:

### LLM & AI
- `langchain` - LLM orchestration framework
- `langchain-community` - Community integrations
- `langgraph` - Multi-agent workflow graphs
- `openai` - OpenAI API client
- `google-generativeai` - Google Gemini API
- `faiss-cpu` - Vector similarity search for RAG

### Discord & Async
- `discord.py` - Python Discord bot framework
- `aiohttp` - Async HTTP requests
- `asyncio` - Asynchronous I/O

### Database & Data
- `pymongo` - MongoDB driver
- `pdfplumber` - PDF parsing for resumes
- `requests` - HTTP library

### Utilities
- `python-dotenv` - Environment variable management
- `pytest` - Testing framework (optional)

### Node.js (package.json)
- `discord.js` - JavaScript Discord bot framework
- `axios` - HTTP client
- `dotenv` - Environment variables

## 🚀 Quick Start Guide

### Prerequisites
- **Python 3.8+** (3.10+ recommended)
- **Node.js 16+** (for optional Node.js bot)
- **MongoDB** - Local or MongoDB Atlas cloud instance
- **Discord Server** - A Discord server for testing
- **Discord Bot Token** - Create from Discord Developer Portal
- **API Keys** (required):
  - OpenAI API key
  - Google Gemini API key
  - JSearch (RapidAPI) key
  - Gmail App Password (for email automation)
- **Ollama** - With Llama3 model (`ollama pull llama3`)

### Installation Steps

#### 1. Clone Repository
```bash
git clone <repository-url>
cd careermate
```

#### 2. Create Python Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Install Node Dependencies (Optional)
```bash
npm install
```

#### 5. Create and Configure .env File
Create `.env` in the project root:
```env
# Discord Bot Tokens
BOT_TOKEN=your_main_bot_token
CAREER_BOT_TOKEN=your_career_bot_token
DISCORD_BOT_TOKEN=your_discord_bot_token
DISCORD_INVITE_LINK=https://discord.gg/your_invite

# MongoDB Configuration
MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/
DB_NAME=careermate
COLLECTION_NAME=students
MONGODB_DB_NAME=alumni_database
MONGODB_COLLECTION_NAME=alumni

# AI/LLM APIs
OPENAI_API_KEY=sk-...your_openai_key
GEMINI_API_KEY=your_gemini_key

# Job Scraping
RAPIDAPI_KEY=your_rapidapi_key

# Email Automation
EMAIL_SENDER=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
DISCORD_INVITE_LINK=https://discord.gg/yourserver

# Discord Channels & Roles
GENERAL_CHANNEL_ID=123456789
STAFF_STU_CHANNEL_ID=123456789
ALUMNI_CHANNEL_ID=123456789

# Optional: Google Generative AI
GOOGLE_API_KEY=your_google_api_key
```

#### 6. Setup Ollama
```bash
# Download and install Ollama from https://ollama.ai
# Then pull the Llama3 model
ollama pull llama3

# Run Ollama (leave running in background)
ollama serve
```

#### 7. Verify Setup
```bash
python alumni_bot/test_setup.py
```

#### 8. Start the Application

**Option A: Discord Bots**
```bash
# Start main job/career bot
python job_bot.py

# In another terminal, start alumni bot
cd alumni_bot
python bot.py
```

**Option B: AI Agent CLI**
```bash
# Test career roadmap
python run.py "Create a career roadmap in AI and ML" 

# Analyze resume
python run.py "Analyze my resume" "path/to/resume.pdf"

# Get job trends
python run.py "What are trending jobs in web development?"
```

**Option C: Windows Batch**
```bash
run_all.bat
```

## 🔧 Usage Examples

### For Students - Discord Commands

1. **Join Server & Get Role**
   - Join CareerMate Discord server
   - Bot automatically assigns role (IT Student, AIDS Student, etc.)
   - Bot asks: "Are you looking for a Job or Internship?"

2. **Specify Your Domain**
   - Select your technical domain/role
   - Bot scrapes relevant opportunities
   - Get job links directly in Discord

3. **Connect with Alumni**
   - Ask: "Connect me with IT department alumni"
   - View alumni profiles with company and contact info
   - Direct messaging for mentorship

4. **Resume Analysis**
   - Upload your resume
   - Bot analyzes and provides improvement suggestions
   - Get actionable feedback

### For Users - AI Chatbot Queries
```
"Create a career roadmap for AI/ML engineer"
"What skills do I need for a DevOps role?"
"Analyze my resume and suggest improvements"
"What are trending tech jobs this year?"
"Tell me about working at Microsoft"
"Find me a frontend developer internship"
```

### For Administrators - Email Campaigns
```bash
# Send bulk notifications to students in IT department
python careermate_mail/automate_mail.py
```

## 📊 System Architecture

### Multi-Agent Workflow (LangGraph)
```
User Input
    ↓
[Intent Classifier] → Determines query type
    ↓
┌─────────────────────────────────────────────┐
├─→ Greeting/Chat → [General Response Agent]
├─→ Resume        → [Resume Analysis Agent]
├─→ Roadmap       → [Career Roadmap Agent]
├─→ Job Trends    → [Job Trends Agent]
└─→ Company       → [Company Insights Agent]
    ↓
[Response Generator] → Uses Llama3/OpenAI/Gemini
    ↓
Output to User
```

### Discord Alumni Connect Flow
```
Student Joins Server
    ↓
[Role Assignment] → Based on department/status
    ↓
[Automatic Questionnaire]
├─→ "Job or Internship?"
├─→ "What domain?"
└─→ "Any specific companies?"
    ↓
[Job Scraper] → Fetches matching opportunities
    ↓
[Display Results] → Links in Discord
    ↓
[Alumni Connector] → Suggest relevant alumni
    ↓
[Networking Thread] → Private discussion channel
```

### Resume Analysis Pipeline
```
Resume Upload (PDF)
    ↓
[PDF Parser] (pdfplumber)
    ↓
[Text Extraction]
    ↓
[Llama3 Analysis] → Local inference
    ↓
[Improvement Suggestions]
    ↓
[Formatted Report] → Discord message
```

### Alumni Network RAG System
```
Alumni Query
    ↓
[Query Parser]
    ↓
[FAISS Vector Search] → Similarity matching
    ↓
[MongoDB Retrieval] → Fetch relevant profiles
    ↓
[LLM Response Generation]
    ↓
[Safe Output] → No schema exposure
    ↓
Formatted Alumni Results
```

## 🔐 Security & Privacy

### Environment Security
- ✅ Never commit `.env` files - Use `.env.example` instead
- ✅ All API keys stored as environment variables
- ✅ Sensitive data never logged or exposed in messages

### Discord Privacy
- ✅ Private threads for personal interactions
- ✅ Role-based access control for channels
- ✅ Sensitive information filtered from responses
- ✅ No database schema exposure through RAG

### Database Security
- ✅ MongoDB connection string from environment
- ✅ Prepared statements prevent injection
- ✅ User data encrypted in transit (HTTPS/TLS)
- ✅ Limited database permissions for bot user

### API Security
- ✅ Rate limiting on API calls
- ✅ Input validation and sanitization
- ✅ HTTPS for all external API calls
- ✅ API key rotation recommended quarterly

### Best Practices
- Enable Discord Server Verification Level
- Use MongoDB IP whitelist
- Regular security audits
- Monitor API usage for anomalies
- Keep dependencies updated

## 📝 Testing & Development

### Running Tests
```bash
# Test environment setup
python alumni_bot/test_setup.py

# Test database connection
python -c "from alumni_bot.database import *; test_connection()"

# Test individual agents
python -c "from backend.agents.resume_agent import *; test_resume_analysis()"
```

### Development Workflow
1. Create feature branch: `git checkout -b feature/your-feature`
2. Make changes and test locally
3. Install dev dependencies: `pip install -r requirements-dev.txt` (if available)
4. Run linting and formatting
5. Commit with clear messages: `git commit -m "Add alumni search feature"`
6. Push and create Pull Request

### Debugging
- Enable debug logging by setting `DEBUG=True` in `.env`
- Check Discord bot status with `/status` command (if implemented)
- Monitor Ollama at `http://localhost:11434`
- View MongoDB Atlas charts for database metrics

## � Documentation

- [API Documentation](docs/API.md) - Coming soon
- [Database Schema](docs/SCHEMA.md) - MongoDB collections structure
- [Discord Commands Reference](docs/COMMANDS.md) - All bot commands
- [Deployment Guide](docs/DEPLOYMENT.md) - Production setup
- [Troubleshooting](docs/TROUBLESHOOTING.md) - Common issues and fixes

## 🤝 Contributing

We welcome contributions! Please:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes with clear commit messages
4. Push to your fork
5. Open a Pull Request with detailed description

Please follow PEP 8 style guide for Python code.

## 📄 License

This project is licensed under the ISC License - see the LICENSE file for details.

## 👥 Team

**CareerMate Development Team** - Building bridges between students, alumni, and career opportunities

## 💬 Support & Contact

- **Discord**: [Join our server](https://discord.gg/yourserver)
- **Email**: support@careermate.dev
- **Issues**: [GitHub Issues](https://github.com/yourrepo/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourrepo/discussions)

## 🙏 Acknowledgments

- Discord.py and Discord.js communities
- LangChain and LangGraph teams
- Ollama for local LLM inference
- MongoDB for flexible data storage
- All contributors and beta testers

## 📈 Roadmap

### v1.1 (Q1 2026)
- [ ] LinkedIn integration for alumni profiles
- [ ] Video interview preparation module
- [ ] Salary negotiation assistant
- [ ] Portfolio review system

### v1.2 (Q2 2026)
- [ ] Mobile app (React Native)
- [ ] Advanced analytics dashboard
- [ ] Peer mentoring matching algorithm
- [ ] Company partnerships program

### v2.0 (Q3 2026)
- [ ] Multi-university federation
- [ ] Blockchain credentials verification
- [ ] AI mock interview system
- [ ] Personalized learning paths

---

**Last Updated**: February 2026  
**Version**: 1.0.0  
**Status**: Active Development
