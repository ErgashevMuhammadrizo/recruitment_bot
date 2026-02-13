# 🤖 Multi-Category Recruitment & Filtering Platform

Professional Telegram bot for recruiting and filtering candidates across multiple categories with dynamic forms, advanced filtering, and PDF export.

## 📋 Features

### 🎯 Core Features
- **Multi-Category System**: Support for unlimited categories (SMM, Dastavchik, Administrator, etc.)
- **Dynamic Forms**: Flexible question system with different types (text, number, phone)
- **Smart Filtering**: Advanced filter engine with hard/soft filters and scoring
- **PDF Export**: Professional PDF reports with candidate information
- **Scalable Architecture**: Easy to extend and customize

### 👤 User Features
- Category selection
- Step-by-step registration process
- Phone number validation
- Profile viewing
- User-friendly interface

### 👨‍💼 Admin Features
- **Category Management**: Add, activate/deactivate, delete categories
- **Question Management**: Create global and category-specific questions
- **Filter System**: 
  - Hard filters (mandatory requirements)
  - Soft filters (scoring system)
  - Multiple operators (=, !=, >, <, >=, <=, contains, in)
- **Export System**: Generate PDF reports with filtered candidates
- **Statistics**: View candidate counts by category

## 🏗 Architecture

```
recruitment_bot/
├── bot.py                  # Main bot file
├── config.py              # Configuration and settings
├── database.py            # Database management
├── models.py              # Data models
├── states.py              # FSM states
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
│
├── handlers/             # Message and callback handlers
│   ├── user.py          # User registration flow
│   └── admin.py         # Admin panel
│
├── services/            # Business logic
│   ├── filter_engine.py # Filtering and scoring
│   └── pdf_generator.py # PDF export
│
├── keyboards/           # Telegram keyboards
│   ├── user_kb.py      # User keyboards
│   └── admin_kb.py     # Admin keyboards
│
└── utils/              # Utilities
    ├── validators.py   # Input validation
    └── formatters.py   # Text formatting
```

## 📊 Database Schema

### Tables
1. **users** - User information and profiles
2. **categories** - Job/service categories
3. **questions** - Form questions (global and category-specific)
4. **question_options** - Multiple choice options
5. **answers** - User responses
6. **filters** - Filtering rules and scoring

## 🚀 Installation

### Prerequisites
- Python 3.9+
- pip

### Step 1: Clone and Setup

```bash
# Navigate to project directory
cd recruitment_bot

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Configure Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env file
nano .env
```

Configure the following:
```env
# Bot Configuration
BOT_TOKEN=your_bot_token_from_@BotFather

# Admin Configuration (comma-separated user IDs)
ADMIN_IDS=123456789,987654321

# Database
DATABASE_PATH=recruitment_bot.db
```

### Step 3: Get Bot Token

1. Open Telegram and search for [@BotFather](https://t.me/BotFather)
2. Send `/newbot` command
3. Follow instructions to create your bot
4. Copy the bot token
5. Paste it in `.env` file

### Step 4: Get Your Admin ID

1. Open Telegram and search for [@userinfobot](https://t.me/userinfobot)
2. Send `/start` command
3. Copy your user ID
4. Paste it in `.env` file under `ADMIN_IDS`

### Step 5: Run the Bot

```bash
python bot.py
```

You should see:
```
INFO - Connecting to database...
INFO - Database connected successfully!
INFO - Bot started!
INFO - Admin IDs: [123456789]
```

## 📱 Usage

### For Users

1. **Start**: Send `/start` to the bot
2. **Select Category**: Choose your category (SMM, Dastavchik, etc.)
3. **Answer Questions**: Fill in the registration form
4. **Complete**: Your application is submitted!
5. **View Info**: Send `/info` to see your profile

### For Admins

1. **Open Admin Panel**: Send `/admin`

2. **Manage Categories**:
   - Add new categories
   - Activate/deactivate categories
   - View all categories

3. **Manage Questions**:
   - Add global questions (for all categories)
   - Add category-specific questions
   - Set question types (text, number, phone)
   - Mark as required/optional

4. **Create Filters**:
   - Select category
   - Choose question to filter
   - Set operator (=, !=, >, <, contains, etc.)
   - Set value to match
   - Assign score
   - Choose filter type:
     - 🔴 Hard filter: Mandatory requirement
     - 🟡 Soft filter: Adds score if matched

5. **Export to PDF**:
   - Select category
   - Bot filters candidates automatically
   - Download professional PDF report

6. **View Statistics**:
   - See total candidates per category
   - View completed vs. incomplete registrations

## 🎨 Customization

### Adding New Categories

Via Bot (Admin):
1. `/admin` → Categories → Add New Category
2. Enter category name
3. Add category-specific questions
4. Create filters if needed

Via Code:
Add to `config.py`:
```python
DEFAULT_CATEGORIES = [
    {'name': 'Your Category', 'is_active': True, 'is_default': True},
]
```

### Adding Question Types

Edit `config.py`:
```python
QUESTION_TYPES = {
    'text': 'Matn javob',
    'number': 'Raqam',
    'phone': 'Telefon raqam',
    'email': 'Email',  # New type
}
```

Then add validation in `utils/validators.py`.

### Customizing PDF Design

Edit `services/pdf_generator.py`:
- Change colors
- Modify layout
- Add company logo
- Customize fonts

## 🔍 Filter System Explained

### Hard Filters (🔴)
- **Mandatory requirements**
- If candidate doesn't match → excluded from results
- Example: "Must have car" for delivery drivers

### Soft Filters (🟡)
- **Scoring system**
- Candidates get points for matching
- Example: "+10 points for 3+ years experience"

### Operators

| Operator | Description | Example |
|----------|-------------|---------|
| `=` | Equals | Experience = 5 |
| `!=` | Not equals | City != Tashkent |
| `>` | Greater than | Age > 25 |
| `<` | Less than | Salary < 1000 |
| `>=` | Greater or equal | Experience >= 3 |
| `<=` | Less or equal | Age <= 30 |
| `contains` | Text contains | Skills contains "Python" |
| `in` | In list | Platform in "Instagram,TikTok" |

## 📄 PDF Export

The PDF export includes:
- **Header**: Category name, total candidates, date
- **Each Candidate**:
  - Name and contact information
  - Total score
  - All answers to questions
- **Professional formatting** with tables and styling

## 🔐 Security

- Admin access controlled by Telegram user IDs
- Input validation for all user data
- SQL injection prevention with parameterized queries
- Phone number format validation

## 🛠 Troubleshooting

### Bot doesn't respond
1. Check if bot is running: `python bot.py`
2. Verify BOT_TOKEN in `.env`
3. Check internet connection

### Can't access admin panel
1. Verify your Telegram ID in ADMIN_IDS
2. Restart the bot
3. Try `/admin` command again

### Database errors
1. Delete `recruitment_bot.db` file
2. Restart bot (will recreate database)

### Phone validation fails
- Format must be: `+998901234567`
- Must start with +998
- Must have exactly 9 digits after +998

## 📊 Example Workflow

### Scenario: Hiring SMM Specialist

1. **Admin Setup**:
   ```
   Category: SMM
   Questions:
   - Experience years? (number)
   - Which platforms? (text)
   - Expected salary? (number)
   
   Filters:
   - Experience >= 2 (Hard, required)
   - Platforms contains "Instagram" (Soft, +15 points)
   - Platforms contains "TikTok" (Soft, +10 points)
   - Salary <= 500 (Soft, +20 points)
   ```

2. **User Applies**:
   ```
   Name: Ali Karimov
   Experience: 3 years
   Platforms: Instagram, TikTok, Facebook
   Salary: 400$
   ```

3. **Filter Results**:
   ```
   ✅ Passes hard filter (3 >= 2)
   ⭐ Gets 15 points (Instagram)
   ⭐ Gets 10 points (TikTok)
   ⭐ Gets 20 points (Salary)
   Total Score: 45 points
   ```

4. **Admin Export**:
   - Downloads PDF with top candidates
   - Sorted by score (highest first)

## 🚀 Advanced Features

### Auto-scoring
- Candidates automatically scored based on filters
- Real-time ranking
- No manual evaluation needed

### Scalability
- Add unlimited categories
- Create unlimited questions
- Set unlimited filters
- Handle thousands of candidates

### Extensibility
- Easy to add new question types
- Custom validators
- Flexible PDF templates
- Integration-ready architecture

## 📞 Support

For issues or questions:
1. Check this README
2. Review error messages in console
3. Verify configuration in `.env`

## 📝 License

This project is provided as-is for recruitment and filtering purposes.

## 🎯 Best Practices

1. **Start Simple**: Begin with one category and a few questions
2. **Test Filters**: Create test users to verify filter logic
3. **Regular Backups**: Backup `recruitment_bot.db` regularly
4. **Clear Questions**: Write clear, specific questions
5. **Logical Filters**: Use filters that make sense for the category

## 🔄 Updates

To update the bot:
1. Pull latest changes
2. Install new dependencies: `pip install -r requirements.txt`
3. Restart bot

---

Built with ❤️ using Python and aiogram
