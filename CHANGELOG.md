# 📝 O'ZGARISHLAR JADVALI (CHANGELOG)

## Versiya 2.0 - 2026-02-13

### ✨ Yangi Funksiyalar

#### 1. Kategoriya Savollarini Ko'rish 📋

**Nima qo'shildi:**
- Har bir kategoriya sahifasiga "❓ Savollarni ko'rish" tugmasi qo'shildi
- Kategoriya uchun barcha savollar (global va maxsus) ko'rsatiladi
- Har bir savol haqida to'liq ma'lumot:
  - Savol turi (📝 matn, 🔢 raqam, 📱 telefon)
  - Majburiyligi (✅/❌)
  - Savol matni
- Savollar guruhlarga ajratilgan:
  - 🌐 Global savollar
  - 📁 Kategoriya maxsus savollari

**Faydasi:**
- Admin qaysi kategoriyada qanday savollar borligini osongina ko'rishi mumkin
- Kategoriya sozlashdan oldin savollarni ko'rib chiqish
- Keraksiz takrorlanishlarni oldini olish

**Foydalanish:**
```
/admin → 📁 Kategoriyalar → [Kategoriyani tanlash] → ❓ Savollarni ko'rish
```

---

#### 2. Kengaytirilgan PDF Eksport 📥

**Nima qo'shildi:**
- Endi 2 xil eksport rejimi mavjud:
  
  **a) 👥 Barcha nomzodlar:**
  - Kategoriya bo'yicha BARCHA tugallangan nomzodlar
  - Filtr qo'llanilmaydi
  - Hamma javoblar va ma'lumotlar kiritiladi
  
  **b) ✅ Filtr bo'yicha:**
  - Faqat filterlardan o'tgan nomzodlar
  - Hard va Soft filterlar ishlatiladi
  - Ball bo'yicha saralangan

**Faydasi:**
- Barcha nomzodlarni umumiy ko'rish uchun
- Eng yaxshi nomzodlarni tanlash uchun
- Moslashuvchan eksport imkoniyati

**Foydalanish:**
```
/admin → 📥 Eksport (PDF) → [Kategoriya] → [Eksport turi]
```

**PDF da nima bor:**
- Sarlavha: "NOMZODLAR RO'YXATI"
- Header ma'lumotlar:
  - Kategoriya nomi
  - Jami nomzodlar soni
  - Yaratilgan sana va vaqt
  - Eksport turi (Barcha/Filtr)
- Har bir nomzod uchun:
  - ISM va Familiya
  - Telefon raqami
  - Umumiy ball
  - Barcha javoblar jadvali
- Har 3 nomzoddan keyin yangi sahifa

---

#### 3. Yaxshilangan Kategoriya Ma'lumotlari 📊

**Nima qo'shildi:**
- Kategoriya sahifasida qo'shimcha ma'lumotlar:
  - Status (✅ Aktiv / ❌ Faol emas)
  - Default belgisi (🔒)
  - **❓ Savollar soni** - YANGI!

**Faydasi:**
- Kategoriya haqida to'liqroq ma'lumot
- Tez navigatsiya
- Kategoriyalarni solishtirish osonroq

---

### 🔧 Texnik O'zgarishlar

#### Yangilangan Fayllar:

**1. handlers/admin.py**
- `view_category_questions()` - YANGI funksiya
- `select_export_category()` - YANGI funksiya
- `export_by_type()` - YANGI funksiya
- `manage_category()` - yangilandi (savollar soni qo'shildi)
- `show_export()` - to'liq qayta yozildi
- Eski `export_category()` o'chirildi

**2. keyboards/admin_kb.py**
- `get_category_actions_keyboard()` - "Savollarni ko'rish" tugmasi qo'shildi
- `get_back_to_category_keyboard()` - YANGI funksiya
- `get_export_category_selector()` - YANGI funksiya
- `get_export_type_selector()` - YANGI funksiya

**3. states.py**
- `selecting_export_type` - YANGI state qo'shildi

**4. models.py**
- Hech qanday o'zgarish yo'q (barcha funksiyalar allaqachon mavjud)

**5. services/pdf_generator.py**
- Hech qanday o'zgarish yo'q (barcha funksiyalar allaqachon mavjud)

---

### 📈 Xususiyatlar Taqqoslash

| Funksiya | Eski Bot | Yangi Bot |
|----------|----------|-----------|
| Kategoriya savollarini ko'rish | ❌ | ✅ |
| Savollar sonini ko'rsatish | ❌ | ✅ |
| Barcha nomzodlarni eksport qilish | ❌ | ✅ |
| Filtr bo'yicha eksport qilish | ✅ | ✅ |
| Eksport turini tanlash | ❌ | ✅ |
| PDF da eksport turi belgisi | ❌ | ✅ |
| Kategoriyaga qaytish tugmasi | ❌ | ✅ |
| Global va maxsus savollarni ajratish | ❌ | ✅ |

---

### 🎯 Ishlash Jarayoni (Workflow)

#### Kategoriya Savollarini Ko'rish:
```
1. /admin buyrug'ini yuboring
2. "📁 Kategoriyalar" tugmasini bosing
3. Kerakli kategoriyani tanlang
4. "❓ Savollarni ko'rish" tugmasini bosing
5. Savollar ro'yxati ko'rsatiladi:
   - 🌐 Global savollar
   - 📁 Maxsus savollar
6. "🔙 Kategoriya sahifasiga" yoki "🏠 Asosiy menu" orqali qaytish
```

#### PDF Eksport:
```
1. /admin buyrug'ini yuboring
2. "📥 Eksport (PDF)" tugmasini bosing
3. Kerakli kategoriyani tanlang
4. Eksport turini tanlang:
   a) "👥 Barcha nomzodlar" - Barchasi yuklab olinadi
   b) "✅ Filtr bo'yicha" - Faqat mos kelganlar
5. PDF yaratiladi va yuboriladi
6. "🔙 Orqaga" tugmasi orqali qaytish
```

---

### 🐛 Tuzatilgan Xatolar

1. **Eksport muammosi:**
   - Ilgari: Faqat filtr bo'yicha eksport
   - Endi: Ikkala variant ham mavjud

2. **Ma'lumot etishmasligi:**
   - Ilgari: Kategoriyada qancha savol borligini bilish mumkin emas edi
   - Endi: Savollar soni va ro'yxati ko'rsatiladi

3. **Navigatsiya muammosi:**
   - Ilgari: Kategoriyadan to'g'ridan-to'g'ri savollarga o'tish yo'q edi
   - Endi: "Savollarni ko'rish" tugmasi orqali tez o'tish

---

### 💡 Foydalanuvchi Uchun Maslahatlar

1. **Kategoriya Sozlashda:**
   - Avval "Savollarni ko'rish" orqali mavjud savollarni ko'rib chiqing
   - Keyin kategoriya filtrlarini sozlang
   - Savol qo'shishdan oldin takrorlanmasligi uchun tekshiring

2. **PDF Eksportda:**
   - **Barcha nomzodlar** - Umumiy ko'rinish, statistika uchun
   - **Filtr bo'yicha** - Eng yaxshi nomzodlarni tanlash uchun
   - Har ikkala variantni ham yuklab oling va solishtiring

3. **Savollar Bilan Ishlashda:**
   - Global savollar barcha kategoriyalarga tegishli
   - Maxsus savollar faqat o'sha kategoriya uchun
   - Savol qo'shishdan oldin turi va majburiyligini aniq belgilang

---

### 🔜 Kelajakdagi Versiyalar

**Rejadagi Yangilanishlar:**

1. **Excel Eksport** (v2.1)
   - PDF o'rniga Excel formatida yuklab olish
   - Filtrlash va tartiblash osonroq

2. **Nomzodlarni Taqqoslash** (v2.2)
   - 2 yoki undan ortiq nomzodlarni yonma-yon ko'rish
   - Javoblarni solishtirish

3. **Email Integratsiya** (v2.3)
   - PDF hisobotlarni email orqali yuborish
   - Avtomatik bildirishnomalar

4. **Kengaytirilgan Statistika** (v2.4)
   - Grafik va diagrammalar
   - Kategoriya bo'yicha tahlil
   - Vaqt bo'yicha trend

5. **Telegram Javob Qabul Qilish** (v2.5)
   - To'g'ridan-to'g'ri Telegram orqali javob berish
   - Real-time baholash

---

### ⚙️ O'rnatish va Yangilash

**Yangi Botni O'rnatish:**
```bash
# 1. Eski botni to'xtatish
pkill -f bot.py

# 2. Yangi fayllarni yuklab olish
unzip improved_recruitment_bot.zip

# 3. Kerakli paketlarni o'rnatish
pip install -r requirements.txt --break-system-packages

# 4. Botni ishga tushirish
chmod +x start.sh
./start.sh
```

**Mavjud Ma'lumotlarni Saqlash:**
- Barcha ma'lumotlar SQLite bazasida saqlanadi
- `recruitment.db` faylini saqlash kifoya
- Yangi versiya o'rnatilganda ma'lumotlar saqlanib qoladi

---

### 📞 Yordam va Qo'llab-quvvatlash

**Muammolar Paydo Bo'lsa:**
1. TESTING.md faylini o'qing
2. Log fayllarini tekshiring
3. Barcha paketlar o'rnatilganligini tekshiring

**Qo'shimcha Savollar:**
- README.md - Umumiy ma'lumot
- FOYDALANUVCHI_QOLLANMASI.md - Foydalanuvchi uchun qo'llanma
- DEPLOYMENT.md - Server sozlash

---

### 🙏 Minnatdorchilik

Ushbu yangilanish foydalanuvchilarning fikr-mulohazalari asosida yaratildi.

**Asosiy talablar:**
1. ✅ Kategoriyada savollarni ko'rish - Amalga oshirildi
2. ✅ Barcha nomzodlarni yuklab olish - Amalga oshirildi
3. ✅ Filtr bo'yicha yuklab olish - Yaxshilandi

---

## Eslatma

Bu versiya to'liq backward-compatible. Ya'ni:
- Barcha eski ma'lumotlar saqlanadi
- Eski funksiyalar ishlashda davom etadi
- Yangi funksiyalar qo'shimcha imkoniyatlar beradi

**Versiya:** 2.0
**Sana:** 2026-02-13
**Til:** O'zbek / Русский / English
