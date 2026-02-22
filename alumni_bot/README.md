# CareerMate Alumni Assistant - Python Discord Bot

A smart, RAG-powered Discord bot that retrieves alumni information from MongoDB.

## Features

✨ **Smart Query Processing**
- Natural language query understanding
- Department, batch, domain, company, email, and name searches
- Intelligent parsing of user queries

🗄️ **MongoDB Integration**
- Direct connection to alumni database
- Efficient querying and filtering
- Support for regex-based searches

🤖 **RAG Architecture**
- Retrieval-Augmented Generation for intelligent responses
- Clean, formatted output for Discord
- No database schema exposure

🛡️ **Privacy-Focused**
- Internal fields hidden from responses
- Only necessary data displayed
- Secure MongoDB connection

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

Edit `.env` file with your credentials:

```env
DISCORD_TOKEN=your_discord_bot_token
MONGODB_URI=your_mongodb_connection_string
MONGODB_DB_NAME=alumni_database
MONGODB_COLLECTION_NAME=alumni
OPENAI_API_KEY=your_openai_key (optional for future enhancements)
```

### 3. Run the Bot

```bash
python bot.py
```

## Commands

### Natural Language Search
```
!alumni List alumni in CSE department
!alumni Show all alumni from 2024 batch
!alumni Who are the AI engineers
```

### Direct Searches
```
!dept CSE                          # Search by department
!batch 2024                        # Search by batch year
!domain Data Scientist             # Search by domain
!email alumni@example.com          # Search by email
!company Google                    # Search by company
!name John Doe                     # Search by name
!help                             # Show help
```

## MongoDB Document Schema

Expected document structure:

```json
{
  "_id": ObjectId,
  "name": "John Doe",
  "department": "CSE",
  "batch": "2024",
  "domain": "Data Scientist",
  "email": "john@example.com",
  "company": "Google",
  "linkedin": "linkedin.com/in/johndoe",
  "discord_id": "123456789",
  "invite_sent": true
}
```

## Architecture

```
bot.py (Main Discord Bot)
  ├── database.py (MongoDB Handler)
  └── rag.py (Query Processing & Formatting)
```

### Components

- **bot.py**: Main Discord bot with command handlers
- **database.py**: MongoDB operations and queries
- **rag.py**: Natural language query parsing and response formatting

## Security Notes

- Never commit `.env` file to version control
- Use environment variables for all sensitive data
- Internal fields like `_id`, `invite_sent` are filtered from responses
- Bot only responds to alumni queries

## Future Enhancements

- [ ] Vector embeddings for semantic search
- [ ] Advanced filtering with multiple criteria
- [ ] Alumni statistics and analytics
- [ ] Direct message support
- [ ] Caching for frequently searched queries

## Support

For issues or questions, contact the CareerMate development team.
