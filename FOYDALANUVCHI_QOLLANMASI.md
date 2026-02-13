# 📱 Foydalanuvchi Qo'llanmasi

## 👤 Oddiy foydalanuvchilar uchun

### Ro'yxatdan o'tish

1. **Botni boshlash**
   - Botni toping
   - `/start` buyrug'ini yuboring

2. **Kategoriya tanlash**
   - Sizga mos kategoriyani tanlang:
     * 📁 SMM
     * 📁 Dastavchik
     * 📁 Administrator
     * va boshqalar

3. **Savollarga javob berish**
   - Har bir savolga to'liq javob bering
   - Telefon raqamni to'g'ri formatda kiriting: `+998901234567`
   - Majburiy savollarni o'tkazib yuborish mumkin emas

4. **Tasdiqlanish**
   - Barcha savollarni javoblagandan keyin
   - Ma'lumotlaringiz saqlandi degan xabar keladi
   - ✅ Tayyor!

### Ma'lumotlarni ko'rish

```
/info yoki "ℹ️ Mening ma'lumotlarim" tugmasini bosing
```

Siz ko'rasiz:
- Ismingiz va familiyangiz
- Telefon raqamingiz
- Kategoriyangiz
- Barcha javoblaringiz

## 👨‍💼 Adminlar uchun

### Admin panelga kirish

```
/admin
```

### 1. Kategoriyalar boshqaruvi

#### Yangi kategoriya qo'shish
1. Admin panel → 📁 Kategoriyalar
2. ➕ Yangi kategoriya
3. Kategoriya nomini kiriting
4. ✅ Tayyor!

#### Kategoriyani o'chirish/yoqish
1. Kategoriyalar ro'yxatidan tanlang
2. Holat tugmasini bosing
3. ✅ Aktiv / ❌ Faol emas

#### Kategoriyani o'chirish
1. Kategoriyani tanlang
2. 🗑 O'chirish tugmasini bosing
3. Tasdiqlang

**Diqqat**: Default kategoriyalarni (🔒) o'chirish mumkin emas!

### 2. Savollar boshqaruvi

#### Global savol qo'shish (hammaga)
1. Admin panel → ❓ Savollar
2. 🌐 Global savollar
3. Savol matnini kiriting
4. Turi: Matn / Raqam / Telefon
5. Majburiy: Ha / Yo'q
6. ✅ Saqlash

#### Kategoriya savoli qo'shish
1. Admin panel → ❓ Savollar
2. Kategoriyani tanlang
3. Savol matnini kiriting
4. Savol turini tanlang
5. ✅ Saqlash

**Maslahat**: 
- Savollarni qisqa va tushunarli qiling
- Majburiy savollarni belgilang

### 3. Filterlar yaratish

#### Filter qo'shish
1. Admin panel → 🔍 Filterlar
2. Kategoriyani tanlang
3. Savolni tanlang
4. Operatorni tanlang:
   - `=` Teng
   - `!=` Teng emas
   - `>` Katta
   - `<` Kichik
   - `>=` Katta yoki teng
   - `<=` Kichik yoki teng
   - `contains` O'z ichiga oladi
   - `in` Ro'yxatda bor

5. Qiymatni kiriting
6. Ballni kiriting (0-100)
7. Filter turini tanlang:
   - 🔴 **Hard filter**: Majburiy shart (mos kelmasa, nomzod chiqariladi)
   - 🟡 **Soft filter**: Ball beradi (mos kelsa ball qo'shiladi)

#### Misollar

**Hard Filter** (Majburiy):
```
Kategoriya: Dastavchik
Savol: Shaxsiy transportingiz bormi?
Operator: =
Qiymat: Ha
Ball: 0
Turi: 🔴 Hard filter
```
Natija: Faqat "Ha" degan nomzodlar qoladi

**Soft Filter** (Ball):
```
Kategoriya: SMM
Savol: Ish tajribangiz necha yil?
Operator: >=
Qiymat: 3
Ball: 20
Turi: 🟡 Soft filter
```
Natija: 3+ yil tajribasi bo'lganlarga +20 ball

#### Filter strategiyasi

1. **Avval hard filterlar**:
   - Asosiy talablar
   - Majburiy shartlar
   - Masalan: haydovchilik guvohnomasi, til bilishi

2. **Keyin soft filterlar**:
   - Qo'shimcha ko'nikmalar
   - Tajriba darajasi
   - Ish haqi kutishi

**Maslahat**: Juda ko'p hard filter qo'ymang, aks holda nomzodlar kam bo'ladi!

### 4. PDF Eksport

#### Nomzodlarni yuklab olish
1. Admin panel → 📥 Eksport (PDF)
2. Kategoriyani tanlang
3. Kuting (PDF yaratilmoqda...)
4. ✅ PDF tayyor!
5. Yuklab oling

PDF da:
- Kategoriya nomi
- Jami nomzodlar soni
- Har bir nomzod:
  * Ism, familiya
  * Telefon
  * Ball
  * Barcha javoblari

**Nomzodlar avtomatik**:
- ✅ Filterlangan
- ⭐ Ball bo'yicha saralangan (eng yuqorisi birinchi)

### 5. Statistika

Admin panel → 📊 Statistika

Ko'rasiz:
- Har kategoriya bo'yicha:
  * Jami nomzodlar
  * Tugallangan arizalar
  * Faol/faol emas holati

## 🎯 Ish jarayoni misoli

### SMM mutaxassis yollash

#### 1-qadam: Kategoriya va savollar
```
Kategoriya: SMM
Savollar:
✅ Ism (global)
✅ Familiya (global)
✅ Telefon (global)
✅ Ish tajribangiz necha yil? (raqam)
✅ Qaysi platformalar? (matn)
✅ Oylik ish haqi kutishingiz? (raqam)
```

#### 2-qadam: Filterlar
```
Hard filterlar:
🔴 Tajriba >= 1 (kamida 1 yil tajriba bo'lishi shart)

Soft filterlar:
🟡 Tajriba >= 3 → +20 ball
🟡 Platformalar contains "Instagram" → +15 ball
🟡 Platformalar contains "TikTok" → +10 ball
🟡 Platformalar contains "Facebook" → +5 ball
🟡 Ish haqi <= 500 → +15 ball
```

#### 3-qadam: Natijalar
```
Nomzod 1: Ali Valiyev
- Tajriba: 4 yil → ✅ pass hard + 20 ball
- Platformalar: Instagram, TikTok → +25 ball
- Ish haqi: 450$ → +15 ball
Jami: 60 ball ⭐⭐⭐

Nomzod 2: Aziza Karimova
- Tajriba: 2 yil → ✅ pass hard + 0 ball
- Platformalar: Facebook → +5 ball
- Ish haqi: 600$ → 0 ball
Jami: 5 ball ⭐

Nomzod 3: Bobur Toshmatov
- Tajriba: 0.5 yil → ❌ hard filter fail
Chiqarildi!
```

#### 4-qadam: PDF yuklab olish
```
PDF da ro'yxat (ball bo'yicha):
1. Ali Valiyev - 60 ball
2. Aziza Karimova - 5 ball
```

## 💡 Maslahatlar

### Adminlar uchun:
1. ✅ Oddiy savollardan boshlang
2. ✅ Hard filterlarni kam ishlatIng
3. ✅ Filterlarni test qiling
4. ✅ Balllarni mantiqiy tarqating
5. ✅ Muntazam PDF yuklab oling

### Foydalanuvchilar uchun:
1. ✅ Savollarni diqqat bilan o'qing
2. ✅ To'liq ma'lumot bering
3. ✅ Telefon raqamni to'g'ri kiriting
4. ✅ Haqiqiy ma'lumot bering

## ❓ Ko'p so'raladigan savollar

**Telefon raqam qabul qilinmayapti?**
- Format: `+998901234567`
- 📱 Telefon raqamni yuborish tugmasidan foydalaning

**Admin panelga kirish mumkin emas?**
- Admin ID ni tekshiring
- Botni qayta ishga tushiring
- `/admin` buyrug'ini qayta yuboring

**Kategoriya o'chirib bo'lmayapti?**
- Default kategoriyalarni (🔒) o'chirish mumkin emas
- Faqat o'zingiz qo'shgan kategoriyalarni o'chirish mumkin

**Filterlar ishlamayapti?**
- Operator va qiymatni tekshiring
- Savol turini tekshiring (matn/raqam)
- Filterlarni qayta yarating

## 🆘 Yordam

Muammo bo'lsa:
1. README.md ni o'qing
2. Konsolda xato xabarlarini tekshiring
3. Bot konfiguratsiyasini tekshiring

---

Muvaffaqiyatli ishlar! 🎯
