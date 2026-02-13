# 📁 Multi-Category Recruitment & Filtering Platform

## 🎯 Project Overview

A professional, scalable Telegram bot for recruiting and filtering candidates across multiple categories with dynamic forms, advanced filtering engine, and automated PDF export.

## ✨ Key Features

### For Users
- Multi-category selection
- Dynamic questionnaire system
- Phone number validation
- Profile viewing
- Simple, intuitive interface

### For Administrators
- Category management (add, edit, delete)
- Question builder (global & category-specific)
- Advanced filter engine (hard/soft filters)
- Automated scoring system
- Professional PDF export
- Real-time statistics

## 🏗 Technical Architecture

### Technology Stack
- **Language**: Python 3.9+
- **Framework**: aiogram 3.4.1 (Telegram Bot API)
- **Database**: SQLite (aiosqlite)
- **PDF**: ReportLab 4.0.9
- **Async**: asyncio

### Design Patterns
- **MVC Architecture**: Separation of concerns
- **FSM**: Finite State Machine for conversation flow
- **Repository Pattern**: Database abstraction
- **Service Layer**: Business logic isolation

### Database Schema

```
┌─────────────┐
│   users     │
├─────────────┤
│ id          │←──┐
│ telegram_id │   │
│ category_id │───┼──→ categories
│ first_name  │   │
│ last_name   │   │
│ phone       │   │
│ is_completed│   │
│ total_score │   │
└─────────────┘   │
                  │
┌─────────────┐   │
│ categories  │←──┘
├─────────────┤
│ id          │←──┐
│ name        │   │
│ is_active   │   │
│ is_default  │   │
└─────────────┘   │
                  │
┌─────────────┐   │
│  questions  │   │
├─────────────┤   │
│ id          │←──┼──┐
│ text        │   │  │
│ type        │   │  │
│ required    │   │  │
│ is_global   │   │  │
│ category_id │───┘  │
│ order       │      │
└─────────────┘      │
                     │
┌─────────────┐      │
│   answers   │      │
├─────────────┤      │
│ id          │      │
│ user_id     │──────┼──→ users
│ question_id │──────┘
│ answer      │
└─────────────┘

┌─────────────┐
│   filters   │
├─────────────┤
│ id          │
│ category_id │───→ categories
│ question_id │───→ questions
│ operator    │
│ value       │
│ score       │
│ is_required │
└─────────────┘
```

## 📊 System Flow

### User Registration Flow
```
START
  ├─→ Select Category
  │     ├─→ Global Questions
  │     │     ├─→ Name
  │     │     ├─→ Surname
  │     │     └─→ Phone
  │     │
  │     └─→ Category Questions
  │           ├─→ Question 1
  │           ├─→ Question 2
  │           └─→ Question N
  │
  └─→ Save & Complete
        └─→ Profile Created ✅
```

### Filter Processing Flow
```
Get Category Users
  │
  ├─→ For Each User:
  │     │
  │     ├─→ Get User Answers
  │     │
  │     ├─→ Apply Filters:
  │     │     │
  │     │     ├─→ Hard Filters (Required):
  │     │     │     └─→ Fail → Exclude User ❌
  │     │     │
  │     │     └─→ Soft Filters (Scoring):
  │     │           └─→ Match → Add Points ⭐
  │     │
  │     └─→ Calculate Total Score
  │
  └─→ Sort by Score (Descending)
        │
        └─→ Return Filtered List
```

## 📦 Project Structure

```
recruitment_bot/
│
├── bot.py                      # Main entry point
├── config.py                   # Configuration
├── database.py                 # Database layer
├── models.py                   # Data models
├── states.py                   # FSM states
├── requirements.txt            # Dependencies
├── .env.example               # Config template
├── .gitignore                 # Git ignore rules
├── start.sh                   # Startup script
│
├── 📁 handlers/               # Request handlers
│   ├── user.py               # User flow
│   └── admin.py              # Admin panel
│
├── 📁 services/              # Business logic
│   ├── filter_engine.py     # Filtering system
│   └── pdf_generator.py     # PDF export
│
├── 📁 keyboards/             # UI keyboards
│   ├── user_kb.py           # User keyboards
│   └── admin_kb.py          # Admin keyboards
│
├── 📁 utils/                 # Utilities
│   ├── validators.py        # Input validation
│   └── formatters.py        # Text formatting
│
├── 📁 exports/               # PDF exports (auto-created)
│
└── 📁 Documentation/
    ├── README.md            # Main documentation
    ├── QUICK_START.md       # Quick start guide
    ├── DEPLOYMENT.md        # Deployment guide
    ├── TESTING.md           # Testing guide
    ├── FOYDALANUVCHI_QOLLANMASI.md  # User guide (UZ)
    └── PROJECT_INFO.md      # This file
```

## 🔧 Core Components

### 1. Filter Engine (`services/filter_engine.py`)

**Purpose**: Advanced candidate filtering and scoring

**Features**:
- Multiple operator support (=, !=, >, <, >=, <=, contains, in)
- Hard filters (mandatory requirements)
- Soft filters (point-based scoring)
- Automatic score calculation
- Type-aware comparisons (text vs numeric)

**Example**:
```python
# Hard filter: Must have 2+ years experience
Filter(
    question="Experience years?",
    operator=">=",
    value="2",
    is_required=True,  # Hard filter
    score=0
)

# Soft filter: Bonus points for Instagram
Filter(
    question="Platforms?",
    operator="contains",
    value="Instagram",
    is_required=False,  # Soft filter
    score=15
)
```

### 2. PDF Generator (`services/pdf_generator.py`)

**Purpose**: Professional PDF report generation

**Features**:
- Clean, professional layout
- Automatic pagination
- Candidate scoring display
- Complete answer history
- Date/time stamping
- Category segmentation

**Output**:
- Header with metadata
- Sorted candidate list (by score)
- Individual candidate profiles
- All question answers
- Contact information

### 3. Dynamic Form System

**Purpose**: Flexible question management

**Features**:
- Global questions (all categories)
- Category-specific questions
- Multiple question types
- Required/optional flags
- Custom ordering
- Type validation

**Question Types**:
- `text`: Free text input
- `number`: Numeric input
- `phone`: Phone number with validation

## 📈 Scalability

### Current Capacity
- **Users**: 10,000+ candidates
- **Categories**: Unlimited
- **Questions**: Unlimited per category
- **Filters**: Unlimited per category
- **Concurrent users**: 100+

### Optimization Options
- **Database**: Migrate to PostgreSQL for >10K users
- **Caching**: Add Redis for frequent queries
- **Load Balancing**: Multiple bot instances
- **Queue System**: Celery for heavy processing

## 🔒 Security Features

1. **Admin Access Control**
   - Telegram ID whitelisting
   - No password exposure

2. **Input Validation**
   - Phone number format checking
   - Type enforcement
   - SQL injection prevention

3. **Data Protection**
   - Environment variable isolation
   - .env file exclusion from Git
   - Secure database access

## 📊 Statistics & Analytics

### Available Metrics
- Total candidates per category
- Completion rate
- Average scores
- Filter effectiveness
- Category popularity

### Future Enhancements
- Candidate trends over time
- Source tracking
- Conversion rates
- A/B testing for questions

## 🚀 Deployment Options

1. **VPS** (Ubuntu/Debian)
   - Full control
   - Best performance
   - Recommended

2. **Docker**
   - Easy deployment
   - Portable
   - Scalable

3. **Heroku**
   - Quick setup
   - Free tier available
   - Auto-scaling

4. **Cloud Functions**
   - Serverless
   - Pay-per-use
   - Auto-scaling

## 💡 Use Cases

### 1. Recruitment Agencies
- Multiple job categories
- Automated screening
- Quick candidate comparison

### 2. HR Departments
- Internal hiring
- Department-specific criteria
- Standardized evaluation

### 3. Service Platforms
- Multi-service provider onboarding
- Quality filtering
- Performance tracking

### 4. Educational Institutions
- Student applications
- Course placement
- Scholarship screening

## 🎓 Learning Resources

### For Developers
- aiogram documentation: https://docs.aiogram.dev/
- Python async: https://docs.python.org/3/library/asyncio.html
- SQLite: https://www.sqlite.org/docs.html
- ReportLab: https://docs.reportlab.com/

### For Admins
- Telegram Bot API: https://core.telegram.org/bots
- Filter strategy guides (in documentation)
- User guides (UZ/EN)

## 🔄 Version History

### v1.0.0 (Current)
- ✅ Multi-category system
- ✅ Dynamic forms
- ✅ Filter engine
- ✅ PDF export
- ✅ Admin panel
- ✅ User profiles
- ✅ Statistics

### Future Roadmap
- [ ] Multi-language support
- [ ] Image upload
- [ ] Calendar integration
- [ ] Email notifications
- [ ] Analytics dashboard
- [ ] API endpoints
- [ ] Mobile app integration

## 📝 License & Credits

**Built with**:
- Python 3.9+
- aiogram 3.4.1
- SQLite
- ReportLab

**Created by**: Professional bot development team
**Purpose**: Streamline recruitment and candidate filtering
**License**: Provided as-is for recruitment purposes

## 🤝 Contributing

To extend this bot:

1. **Add Question Type**:
   - Update `config.QUESTION_TYPES`
   - Add validator in `utils/validators.py`
   - Update handler logic

2. **Add Filter Operator**:
   - Update `config.OPERATORS`
   - Implement in `services/filter_engine.py`

3. **Customize PDF**:
   - Modify `services/pdf_generator.py`
   - Adjust layout/styling

4. **Add Feature**:
   - Create new service/handler
   - Update documentation
   - Test thoroughly

## 📞 Support & Maintenance

### Regular Maintenance
- Database backups (daily recommended)
- Log monitoring
- Performance optimization
- Security updates

### Common Tasks
- Add category: Admin panel
- Add question: Admin panel
- Modify filter: Admin panel
- Export data: Admin panel
- View stats: Admin panel

## 🎯 Best Practices

### For Optimal Performance
1. Limit global questions to 5-7
2. Use hard filters sparingly
3. Set reasonable score ranges (0-100)
4. Regular database cleanup
5. Monitor bot performance

### For Best Results
1. Clear, specific questions
2. Logical filter criteria
3. Regular PDF exports
4. Candidate feedback integration
5. Continuous optimization

---

**Project Status**: Production Ready ✅
**Last Updated**: February 2026
**Maintenance**: Active
