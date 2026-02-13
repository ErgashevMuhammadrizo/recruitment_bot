# 🚀 Deployment Guide

Deploy your recruitment bot to a server for 24/7 operation.

## Option 1: VPS Deployment (Recommended)

### Requirements
- Ubuntu 20.04+ or Debian 11+
- 1GB RAM minimum
- Python 3.9+
- Root or sudo access

### Step 1: Server Setup

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python
sudo apt install python3 python3-pip python3-venv -y

# Install screen (for background operation)
sudo apt install screen -y
```

### Step 2: Upload Bot

```bash
# Create directory
mkdir -p ~/recruitment_bot
cd ~/recruitment_bot

# Upload files (use SFTP, SCP, or Git)
# Or clone from Git:
# git clone <your-repo-url> .
```

### Step 3: Install Dependencies

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### Step 4: Configure

```bash
# Create .env file
nano .env
```

Add your configuration:
```env
BOT_TOKEN=your_bot_token
ADMIN_IDS=your_telegram_id
DATABASE_PATH=recruitment_bot.db
```

### Step 5: Run Bot

#### Method A: Screen (Simple)

```bash
# Start screen session
screen -S recruitment_bot

# Run bot
python3 bot.py

# Detach from screen: Ctrl+A, then D
# Reattach: screen -r recruitment_bot
```

#### Method B: Systemd (Professional)

Create service file:
```bash
sudo nano /etc/systemd/system/recruitment-bot.service
```

Add content:
```ini
[Unit]
Description=Recruitment Bot
After=network.target

[Service]
Type=simple
User=your_username
WorkingDirectory=/home/your_username/recruitment_bot
Environment="PATH=/home/your_username/recruitment_bot/venv/bin"
ExecStart=/home/your_username/recruitment_bot/venv/bin/python bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
# Reload systemd
sudo systemctl daemon-reload

# Enable service
sudo systemctl enable recruitment-bot

# Start service
sudo systemctl start recruitment-bot

# Check status
sudo systemctl status recruitment-bot

# View logs
sudo journalctl -u recruitment-bot -f
```

## Option 2: Docker Deployment

### Create Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "bot.py"]
```

### Create docker-compose.yml

```yaml
version: '3.8'

services:
  bot:
    build: .
    container_name: recruitment_bot
    restart: unless-stopped
    env_file:
      - .env
    volumes:
      - ./recruitment_bot.db:/app/recruitment_bot.db
      - ./exports:/app/exports
```

### Deploy

```bash
# Build and start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

## Option 3: Heroku Deployment

### Requirements
- Heroku account
- Heroku CLI installed

### Setup

```bash
# Login to Heroku
heroku login

# Create app
heroku create your-recruitment-bot

# Set environment variables
heroku config:set BOT_TOKEN=your_bot_token
heroku config:set ADMIN_IDS=your_telegram_id

# Create Procfile
echo "worker: python bot.py" > Procfile

# Deploy
git add .
git commit -m "Deploy to Heroku"
git push heroku main

# Scale worker
heroku ps:scale worker=1

# View logs
heroku logs --tail
```

## Monitoring & Maintenance

### Check Bot Status

```bash
# If using systemd
sudo systemctl status recruitment-bot

# If using screen
screen -r recruitment_bot

# If using Docker
docker-compose ps
```

### View Logs

```bash
# Systemd
sudo journalctl -u recruitment-bot -f

# Screen
# Reattach to screen session

# Docker
docker-compose logs -f
```

### Restart Bot

```bash
# Systemd
sudo systemctl restart recruitment-bot

# Screen
screen -r recruitment_bot
# Ctrl+C to stop, then python3 bot.py

# Docker
docker-compose restart
```

### Backup Database

```bash
# Create backup
cp recruitment_bot.db recruitment_bot_backup_$(date +%Y%m%d).db

# Automated daily backup
echo "0 3 * * * cp /path/to/recruitment_bot.db /path/to/backups/recruitment_bot_backup_\$(date +\%Y\%m\%d).db" | crontab -
```

### Update Bot

```bash
# Stop bot
sudo systemctl stop recruitment-bot  # or screen/docker method

# Pull updates
git pull  # if using Git
# or upload new files

# Install new dependencies
source venv/bin/activate
pip install -r requirements.txt

# Restart bot
sudo systemctl start recruitment-bot
```

## Security Best Practices

1. **Keep .env secure**
   ```bash
   chmod 600 .env
   ```

2. **Use firewall**
   ```bash
   sudo ufw allow ssh
   sudo ufw enable
   ```

3. **Regular updates**
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```

4. **Monitor logs regularly**
   ```bash
   sudo journalctl -u recruitment-bot --since today
   ```

5. **Backup regularly**
   - Database: daily
   - Code: version control (Git)

## Performance Optimization

### For Heavy Load (1000+ users)

1. **Use PostgreSQL** instead of SQLite:
   ```bash
   # Install PostgreSQL
   sudo apt install postgresql postgresql-contrib
   
   # Create database
   sudo -u postgres createdb recruitment_bot
   
   # Update database.py to use PostgreSQL
   ```

2. **Add Redis for caching**:
   ```bash
   # Install Redis
   sudo apt install redis-server
   
   # Configure caching in bot
   ```

3. **Use reverse proxy**:
   ```bash
   # Install nginx
   sudo apt install nginx
   ```

## Troubleshooting

### Bot stops unexpectedly

**Check logs:**
```bash
sudo journalctl -u recruitment-bot -n 100
```

**Common issues:**
- Out of memory → Increase server RAM
- Network issues → Check internet connection
- Database locked → Restart bot

### Database errors

**Solution:**
```bash
# Backup current database
cp recruitment_bot.db recruitment_bot.db.backup

# Stop bot
sudo systemctl stop recruitment-bot

# Delete and recreate
rm recruitment_bot.db

# Start bot (will recreate database)
sudo systemctl start recruitment-bot
```

### High memory usage

**Monitor:**
```bash
top
htop
```

**Solution:**
- Restart bot daily via cron
- Optimize database queries
- Increase server resources

## Support

For deployment issues:
1. Check logs first
2. Verify configuration
3. Test locally before deploying
4. Ensure all dependencies are installed

---

Happy deploying! 🚀
