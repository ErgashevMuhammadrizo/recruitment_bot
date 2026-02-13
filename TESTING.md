# 🧪 Testing Guide

Complete testing checklist for the Recruitment Bot.

## Pre-Deployment Testing

### 1. Configuration Testing

#### Test .env file
```bash
# Verify BOT_TOKEN format
echo $BOT_TOKEN | grep -E '^[0-9]+:[A-Za-z0-9_-]{35}$'

# Verify ADMIN_IDS
echo $ADMIN_IDS | grep -E '^[0-9]+(,[0-9]+)*$'
```

#### Expected Results:
- ✅ BOT_TOKEN matches pattern
- ✅ ADMIN_IDS contains valid user IDs

### 2. Database Testing

#### Start bot and check database creation
```bash
python bot.py
# Ctrl+C after "Bot started!"
ls -lh recruitment_bot.db
```

#### Expected Results:
- ✅ recruitment_bot.db file created
- ✅ File size > 0 bytes
- ✅ No error messages

#### Verify tables
```bash
sqlite3 recruitment_bot.db "SELECT name FROM sqlite_master WHERE type='table';"
```

#### Expected Output:
```
users
categories
questions
question_options
answers
filters
```

### 3. User Flow Testing

#### Test 1: New User Registration

**Steps:**
1. Start bot: `/start`
2. Select category: `SMM`
3. Enter name: `Test User`
4. Enter surname: `Testov`
5. Enter phone: `+998901234567`
6. Answer category questions

**Expected Results:**
- ✅ Welcome message appears
- ✅ Category buttons display
- ✅ Questions appear in order
- ✅ Phone validation works
- ✅ Completion message shows
- ✅ User saved in database

#### Test 2: View User Info

**Steps:**
1. Send: `/info`

**Expected Results:**
- ✅ Profile displays correctly
- ✅ All answers shown
- ✅ Category name shown
- ✅ Formatting is correct

#### Test 3: Phone Validation

**Test Invalid Formats:**
```
❌ 901234567 → Should reject
❌ +9989012345 → Should reject
❌ 998901234567 → Should accept after auto-format
✅ +998901234567 → Should accept
```

**Expected Results:**
- ✅ Invalid formats rejected
- ✅ Clear error message
- ✅ Valid format accepted

### 4. Admin Flow Testing

#### Test 1: Admin Access

**Steps:**
1. Send: `/admin`

**Expected Results:**
- ✅ Admin panel opens
- ✅ All menu buttons visible:
  - 📁 Kategoriyalar
  - ❓ Savollar
  - 🔍 Filterlar
  - 📥 Eksport (PDF)
  - 📊 Statistika

#### Test 2: Category Management

**Add Category:**
1. Admin → Kategoriyalar
2. ➕ Yangi kategoriya
3. Enter: `Test Category`

**Expected Results:**
- ✅ Category added
- ✅ Appears in list
- ✅ Status: ✅ Active

**Toggle Category:**
1. Select category
2. Click toggle button

**Expected Results:**
- ✅ Status changes
- ✅ ❌ appears for inactive

**Delete Category:**
1. Select non-default category
2. Click 🗑 O'chirish

**Expected Results:**
- ✅ Category deleted
- ✅ Removed from list
- ✅ Default categories can't be deleted

#### Test 3: Question Management

**Add Global Question:**
1. Admin → Savollar
2. 🌐 Global savollar
3. Enter: `Test global question?`
4. Type: Matn
5. Required: Ha

**Expected Results:**
- ✅ Question added
- ✅ Confirmation message
- ✅ Question shows for all categories

**Add Category Question:**
1. Admin → Savollar
2. Select: SMM
3. Enter: `Test SMM question?`
4. Type: Raqam
5. Required: Yo'q

**Expected Results:**
- ✅ Question added
- ✅ Only shows for SMM category
- ✅ Can be optional

#### Test 4: Filter System

**Create Hard Filter:**
1. Admin → Filterlar
2. Select: SMM
3. Select question: `Ish tajribangiz necha yil?`
4. Operator: `>=`
5. Value: `2`
6. Score: `0`
7. Type: 🔴 Hard filter

**Expected Results:**
- ✅ Filter created
- ✅ Red indicator shows
- ✅ Users with <2 years excluded

**Create Soft Filter:**
1. Admin → Filterlar
2. Select: SMM
3. Select question: `Ish tajribangiz necha yil?`
4. Operator: `>=`
5. Value: `5`
6. Score: `20`
7. Type: 🟡 Soft filter

**Expected Results:**
- ✅ Filter created
- ✅ Yellow indicator shows
- ✅ Users with 5+ years get +20 points

#### Test 5: PDF Export

**Steps:**
1. Create test users (3-5 users)
2. Admin → Eksport
3. Select category
4. Wait for PDF generation

**Expected Results:**
- ✅ "PDF yaratilmoqda..." message
- ✅ PDF file sent
- ✅ File opens correctly
- ✅ All candidates listed
- ✅ Scores calculated correctly
- ✅ Answers displayed
- ✅ Sorted by score (highest first)

#### Test 6: Statistics

**Steps:**
1. Admin → Statistika

**Expected Results:**
- ✅ All categories listed
- ✅ User counts accurate
- ✅ Completed vs total shown
- ✅ Status indicators correct

### 5. Filter Engine Testing

#### Test Numeric Operators

**Setup:**
- Question: Experience (years)
- Test users: 1, 3, 5, 7 years

**Tests:**

| Operator | Value | Expected Pass |
|----------|-------|---------------|
| `=` | 5 | Only 5 |
| `!=` | 5 | 1, 3, 7 |
| `>` | 3 | 5, 7 |
| `<` | 5 | 1, 3 |
| `>=` | 5 | 5, 7 |
| `<=` | 5 | 1, 3, 5 |

**Verification:**
```sql
-- Check database
SELECT first_name, total_score FROM users WHERE category_id=1;
```

#### Test Text Operators

**Setup:**
- Question: Skills
- Test users: 
  - "Python, JavaScript"
  - "Java, C++"
  - "Python"

**Tests:**

| Operator | Value | Expected Pass |
|----------|-------|---------------|
| `=` | Python | Only "Python" |
| `contains` | Python | "Python, JavaScript" and "Python" |
| `in` | Python,Java | All except "Java, C++" |

#### Test Combined Filters

**Setup:**
1. Hard filter: Experience >= 2
2. Soft filter: Skills contains "Python" (+10)
3. Soft filter: Experience >= 5 (+20)

**Test Cases:**

| User | Exp | Skills | Pass Hard | Score |
|------|-----|--------|-----------|-------|
| A | 1 | Python | ❌ | - |
| B | 3 | Python | ✅ | 10 |
| C | 6 | Python | ✅ | 30 |
| D | 3 | Java | ✅ | 0 |

**Verification:**
- ✅ User A excluded
- ✅ User B: 10 points
- ✅ User C: 30 points (10+20)
- ✅ User D: 0 points
- ✅ PDF sorted: C, B, D

### 6. Edge Cases Testing

#### Empty Data
- ✅ Export with 0 users → Clear message
- ✅ Category with 0 questions → Warning
- ✅ No filters → All users pass with 0 score

#### Large Data
- ✅ 100+ users → Pagination works
- ✅ Long answers → No truncation errors
- ✅ Many filters → All applied correctly

#### Special Characters
- ✅ Names with apostrophes: O'Connor
- ✅ Cyrillic characters: Абдуллаев
- ✅ Numbers in text: 1st place

#### Concurrent Users
- ✅ Multiple users registering simultaneously
- ✅ Admin editing while users register
- ✅ No database locks

### 7. Performance Testing

#### Response Time
- ✅ /start responds < 1 second
- ✅ Question loading < 0.5 seconds
- ✅ Admin panel < 1 second
- ✅ PDF generation (10 users) < 5 seconds
- ✅ PDF generation (100 users) < 30 seconds

#### Memory Usage
```bash
# Monitor memory
top -p $(pgrep -f bot.py)
```

**Expected:**
- ✅ < 100MB RAM for basic operation
- ✅ < 200MB RAM with 100 active users
- ✅ No memory leaks over 24 hours

### 8. Error Handling Testing

#### Network Errors
- ✅ Telegram API down → Retry logic works
- ✅ Rate limiting → Backoff implemented
- ✅ Timeout → User notified

#### Database Errors
- ✅ Database locked → Retry successful
- ✅ Connection lost → Reconnect works
- ✅ Corrupted DB → Error message clear

#### User Input Errors
- ✅ Empty message → Validation catches
- ✅ Invalid phone → Clear error
- ✅ Text instead of number → Proper handling

## Automated Testing

### Create Test Script

```python
# test_bot.py
import asyncio
from database import db
from models import Category, User, Question

async def test_database():
    await db.connect()
    
    # Test category creation
    categories = await Category.get_all_active()
    assert len(categories) >= 3, "Default categories not created"
    
    # Test question retrieval
    questions = await Question.get_for_category(1)
    assert len(questions) > 0, "No questions for category"
    
    await db.close()
    print("✅ All database tests passed!")

if __name__ == '__main__':
    asyncio.run(test_database())
```

Run:
```bash
python test_bot.py
```

## Pre-Production Checklist

- [ ] All user flows tested
- [ ] All admin functions tested
- [ ] Filter logic verified
- [ ] PDF export works
- [ ] Phone validation works
- [ ] Database operations successful
- [ ] No console errors
- [ ] Memory usage acceptable
- [ ] Response times acceptable
- [ ] Error handling works
- [ ] Edge cases handled
- [ ] Documentation complete
- [ ] .env properly configured
- [ ] Backup strategy in place

## Production Monitoring

### Daily Checks
- [ ] Bot responds to /start
- [ ] Admin panel accessible
- [ ] Database file size reasonable
- [ ] No error logs

### Weekly Checks
- [ ] Export PDF for each category
- [ ] Review user statistics
- [ ] Check filter effectiveness
- [ ] Backup database

### Monthly Checks
- [ ] Review and update questions
- [ ] Adjust filter criteria
- [ ] Optimize database
- [ ] Update documentation

---

Happy testing! 🧪
