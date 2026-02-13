import os
from dotenv import load_dotenv

load_dotenv()

# Bot settings
BOT_TOKEN = os.getenv('BOT_TOKEN')
ADMIN_IDS = [int(id.strip()) for id in os.getenv('ADMIN_IDS', '').split(',') if id.strip()]

# Database settings
DATABASE_PATH = os.getenv('DATABASE_PATH', 'recruitment_bot.db')

# Question types
QUESTION_TYPES = {
    'text': 'Matn javob',
    'number': 'Raqam',
    'choice': 'Tanlov',
    'phone': 'Telefon raqam',
}

# Filter operators
OPERATORS = {
    '=': 'Teng',
    '!=': 'Teng emas',
    '>': 'Katta',
    '<': 'Kichik',
    '>=': 'Katta yoki teng',
    '<=': 'Kichik yoki teng',
    'contains': 'O\'z ichiga oladi',
    'in': 'Ro\'yxatda bor',
}

# Default global questions
DEFAULT_QUESTIONS = [
    {
        'text': '👤 Ismingizni kiriting:',
        'type': 'text',
        'required': True,
        'is_global': True,
        'order': 1
    },
    {
        'text': '👤 Familiyangizni kiriting:',
        'type': 'text',
        'required': True,
        'is_global': True,
        'order': 2
    },
    {
        'text': '📱 Telefon raqamingizni kiriting (format: +998901234567):',
        'type': 'phone',
        'required': True,
        'is_global': True,
        'order': 3
    },
    {
        'text': '📍 Qayerda yashaysiz?',
        'type': 'choice',
        'required': True,
        'is_global': True,
        'order': 4,
        'options': [
            "Toshkent shahri",
            "Toshkent viloyati",
            "Samarqand",
            "Buxoro",
            "Namangan",
            "Farg'ona",
            "Andijon",
            "Jizzax",
            "Sirdaryo",
            "Qashqadaryo",
            "Surxondaryo",
            "Xorazm"
        ]
    },
]

# Default categories
DEFAULT_CATEGORIES = [
    {'name': 'SMM', 'is_active': True, 'is_default': True},
    {'name': 'Dastavchik', 'is_active': True, 'is_default': True},
    {'name': 'Administrator', 'is_active': True, 'is_default': True},
]

# Default SMM questions
DEFAULT_SMM_QUESTIONS = [
    {
        'text': '💼 Ish tajribangiz necha yil?',
        'type': 'number',
        'required': True,
        'is_global': False,
        'order': 4
    },
    {
        'text': '📱 Qaysi platformalarda ishlaysiz? (Instagram, TikTok, Facebook...)',
        'type': 'text',
        'required': True,
        'is_global': False,
        'order': 5
    },
    {
        'text': '💰 Oylik ish haqi kutishingiz ($)?',
        'type': 'number',
        'required': True,
        'is_global': False,
        'order': 6
    },
]

# Default Dastavchik questions
DEFAULT_DASTAVCHIK_QUESTIONS = [
    {
        'text': '🚗 Shaxsiy transportingiz bormi? (Ha/Yo\'q)',
        'type': 'text',
        'required': True,
        'is_global': False,
        'order': 4
    },
    {
        'text': '⏰ Kunlik necha soat ishlashingiz mumkin?',
        'type': 'number',
        'required': True,
        'is_global': False,
        'order': 5
    },
    {
        'text': '📍 Qaysi hududlarda ishlashingiz mumkin?',
        'type': 'text',
        'required': True,
        'is_global': False,
        'order': 6
    },
]

# Default Administrator questions
DEFAULT_ADMIN_QUESTIONS = [
    {
        'text': '💻 Kompyuter dasturlari bilan ishlash darajangiz (1-10)?',
        'type': 'number',
        'required': True,
        'is_global': False,
        'order': 4
    },
    {
        'text': '🎓 Ma\'lumotingiz (Oliy/O\'rta maxsus/O\'rta)?',
        'type': 'text',
        'required': True,
        'is_global': False,
        'order': 5
    },
    {
        'text': '🌐 Ingliz tilini bilish darajangiz (1-10)?',
        'type': 'number',
        'required': True,
        'is_global': False,
        'order': 6
    },
]
