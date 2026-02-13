# 🚀 Quick Start Guide

Get your recruitment bot running in 5 minutes!

## Step 1: Get Bot Token (2 minutes)

1. Open Telegram
2. Search for [@BotFather](https://t.me/BotFather)
3. Send: `/newbot`
4. Choose a name: `My Recruitment Bot`
5. Choose a username: `my_recruitment_bot` (must end with 'bot')
6. **Copy the token** (looks like: `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`)

## Step 2: Get Your Admin ID (1 minute)

1. Search for [@userinfobot](https://t.me/userinfobot)
2. Send: `/start`
3. **Copy your ID** (a number like: `123456789`)

## Step 3: Configure Bot (1 minute)

```bash
# Copy example config
cp .env.example .env

# Edit config
nano .env
```

Paste your values:
```env
BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz
ADMIN_IDS=123456789
DATABASE_PATH=recruitment_bot.db
```

Save and exit (Ctrl+X, then Y, then Enter)

## Step 4: Install & Run (1 minute)

```bash
# Install dependencies
pip install -r requirements.txt

# Start bot
python bot.py
```

OR use the startup script:
```bash
./start.sh
```

## ✅ Test It!

1. Open Telegram
2. Search for your bot username
3. Send: `/start`
4. You should see category selection!

### Test Admin Panel:
1. Send: `/admin`
2. You should see the admin menu!

## 🎉 You're Done!

Your bot is now running with:
- ✅ 3 default categories (SMM, Dastavchik, Administrator)
- ✅ Basic questions for each category
- ✅ Full admin panel access
- ✅ PDF export ready

## 📝 Next Steps

1. **Customize Categories**: `/admin` → Categories
2. **Add Questions**: `/admin` → Questions
3. **Create Filters**: `/admin` → Filters
4. **Export Results**: `/admin` → Export

## 🆘 Common Issues

### Bot doesn't start
- Check if BOT_TOKEN is correct
- Make sure you saved `.env` file

### Can't access /admin
- Verify ADMIN_IDS matches your Telegram ID
- Restart the bot

### "Module not found" error
```bash
pip install -r requirements.txt
```

## 📖 Need More Help?

Read the full [README.md](README.md) for detailed documentation.

---

Happy recruiting! 🎯
