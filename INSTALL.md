# 🚀 YANGILANGAN BOT - TEZKOR O'RNATISH

## 📦 Paketda Nima Bor?

Ushbu ZIP fayldagi yangilangan recruitment bot quyidagi muammolarni hal qiladi:

### ✅ Hal Qilingan Muammolar:

1. **Kategoriyada Savollarni Ko'rish** 
   - Har bir kategoriyada qanday savollar borligini ko'rish imkoniyati
   - Global va maxsus savollarni alohida ko'rsatish
   - Savol turi va majburiyligi haqida ma'lumot

2. **Kengaytirilgan PDF Eksport**
   - Barcha nomzodlarni yuklab olish (filtr qo'llamasdan)
   - Filtr bo'yicha nomzodlarni yuklab olish
   - Har bir tur uchun alohida PDF

3. **Yaxshilangan Interfeys**
   - Kategoriya ma'lumotlarida savollar soni ko'rsatiladi
   - Qulayroq navigatsiya
   - Professional PDF formatda hisobotlar

---

## 🔧 TEZKOR O'RNATISH

### 1-Qadam: Eski Botni To'xtatish (agar ishlab turgan bo'lsa)

```bash
# Botni to'xtatish
pkill -f bot.py

# yoki process ID orqali
ps aux | grep bot.py
kill [PROCESS_ID]
```

### 2-Qadam: Fayllarni Ochish

```bash
# ZIP faylni ochish
unzip improved_recruitment_bot.zip

# Papkaga o'tish
cd improved_bot
```

### 3-Qadam: Ma'lumotlarni Saqlash (Muhim!)

Agar sizda eski bot ishlayotgan bo'lsa va ma'lumotlarni saqlamoqchi bo'lsangiz:

```bash
# Eski recruitment.db faylini nusxalash
cp /eski/bot/papkasi/recruitment.db ./recruitment.db
```

Yoki yangi boshlamoqchi bo'lsangiz, bu qadamni o'tkazib yuboring.

### 4-Qadam: Konfiguratsiya

`config.py` faylini ochib, o'zgarishlar kiriting:

```python
# config.py
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"  # Bot tokeningizni kiriting

ADMIN_IDS = [123456789]  # Admin Telegram ID larini kiriting
```

### 5-Qadam: Python Paketlarni O'rnatish

```bash
pip install -r requirements.txt --break-system-packages
```

### 6-Qadam: Botni Ishga Tushirish

```bash
# Ishga tushirish skriptiga ruxsat berish
chmod +x start.sh

# Botni ishga tushirish
./start.sh
```

Yoki to'g'ridan-to'g'ri:

```bash
python3 bot.py
```

---

## 📋 TIZIM TALABLARI

- **Python:** 3.8 yoki yuqori
- **OS:** Linux (Ubuntu 20.04+, Debian 10+), macOS, Windows
- **RAM:** Minimum 512MB
- **Disk:** 100MB

---

## 🔍 TEKSHIRISH

Bot to'g'ri ishlab turganligini tekshirish:

1. Telegram'da botingizni oching
2. `/start` buyrug'ini yuboring
3. `/admin` buyrug'ini yuboring (admin bo'lsangiz)
4. Admin panelda:
   - `📁 Kategoriyalar` → [Kategoriya] → `❓ Savollarni ko'rish`
   - `📥 Eksport (PDF)` → [Kategoriya] → `👥 Barcha nomzodlar`

---

## 📚 HUJJATLAR

Qo'shimcha ma'lumot uchun:

- **CHANGELOG.md** - Barcha o'zgarishlar ro'yxati
- **README_IMPROVEMENTS.md** - Yangilanishlar haqida batafsil
- **README.md** - Umumiy bot haqida ma'lumot
- **FOYDALANUVCHI_QOLLANMASI.md** - Foydalanuvchi qo'llanmasi
- **DEPLOYMENT.md** - Server sozlash
- **TESTING.md** - Test qilish bo'yicha qo'llanma

---

## ⚡ TEZKOR MASLAHATLAR

### Kategoriya Savollarini Ko'rish:
```
/admin → Kategoriyalar → [Kategoriya] → ❓ Savollarni ko'rish
```

### PDF Eksport (Barcha):
```
/admin → Eksport (PDF) → [Kategoriya] → 👥 Barcha nomzodlar
```

### PDF Eksport (Filtr):
```
/admin → Eksport (PDF) → [Kategoriya] → ✅ Filtr bo'yicha
```

---

## 🐛 MUAMMOLARNI HAL QILISH

### Bot ishlamayapti?

1. **Token noto'g'ri:**
   ```bash
   # config.py faylini tekshiring
   cat config.py | grep BOT_TOKEN
   ```

2. **Paketlar o'rnatilmagan:**
   ```bash
   pip install -r requirements.txt --break-system-packages
   ```

3. **Port band:**
   ```bash
   # Boshqa botni to'xtatish
   pkill -f bot.py
   ```

### Admin panel ishlamayapti?

1. **Admin ID noto'g'ri:**
   - config.py da ADMIN_IDS ro'yxatini tekshiring
   - Telegram ID ni to'g'ri kiritilganligini tasdiqlang

2. **Ma'lumotlar bazasi muammosi:**
   ```bash
   # Bazani qayta yaratish
   rm recruitment.db
   python3 bot.py
   ```

### PDF yaratilmayapti?

1. **ReportLab o'rnatilmagan:**
   ```bash
   pip install reportlab --break-system-packages
   ```

2. **Ruxsat yo'q:**
   ```bash
   mkdir -p exports
   chmod 755 exports
   ```

---

## 🎯 KEYINGI QADAMLAR

1. Botni ishga tushiring
2. Kategoriyalar yarating
3. Savollar qo'shing
4. Filterlar sozlang
5. Foydalanuvchilarni qabul qiling
6. PDF hisobotlarni yuklab oling

---

## 💬 YORDAM

Agar qo'shimcha yordam kerak bo'lsa:

1. **TESTING.md** faylini o'qing - test bo'yicha ma'lumotlar
2. **PROJECT_INFO.md** faylini o'qing - loyiha strukturasi
3. Log fayllarini tekshiring - xatolar haqida ma'lumot

---

## ✅ TAYYOR!

Bot ishga tushdi! Endi:
- ✅ Kategoriya savollarini ko'rish mumkin
- ✅ Barcha nomzodlarni PDF ga yuklab olish mumkin
- ✅ Filtr bo'yicha nomzodlarni yuklab olish mumkin
- ✅ Professional hisobotlar yaratish mumkin

**Omad tilaymiz!** 🚀

---

**Versiya:** 2.0
**Sana:** 2026-02-13
**Muallif:** Recruitment Bot Team
