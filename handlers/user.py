from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from models import User, Category, Question, Answer
from states import UserRegistration
from keyboards import user_kb
from html import escape
from utils.validators import validate_phone, validate_number, validate_text, format_phone, sanitize_input
from utils.formatters import format_user_info

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    """Start command handler"""
    telegram_id = message.from_user.id
    
    # Check if user exists
    user = await User.get_by_telegram_id(telegram_id)
    
    if user and user['is_completed']:
        await message.answer(
            f"👋 Xush kelibsiz, {user['first_name']}!\n\n"
            "Siz allaqachon ro'yxatdan o'tgansiz.\n\n"
            "Ma'lumotlaringizni ko'rish uchun /info buyrug'ini yuboring.",
            reply_markup=user_kb.get_main_menu_keyboard()
        )
        return
    
    # New user or incomplete registration
    if not user:
        await User.create(telegram_id)
    
    # Get active categories
    categories = await Category.get_all_active()
    
    if not categories:
        await message.answer(
            "❌ Hozirda faol kategoriyalar mavjud emas.\n"
            "Iltimos, keyinroq qayta urinib ko'ring."
        )
        return
    
    await message.answer(
        "👋 Xush kelibsiz!\n\n"
        "Iltimos, o'zingizga mos kategoriyani tanlang:",
        reply_markup=user_kb.get_category_keyboard(categories)
    )
    await state.set_state(UserRegistration.waiting_for_category)


@router.callback_query(F.data.startswith('select_category:'), UserRegistration.waiting_for_category)
async def process_category_selection(callback: CallbackQuery, state: FSMContext):
    """Process category selection"""
    category_id = int(callback.data.split(':')[1])
    telegram_id = callback.from_user.id
    
    # Update user category
    await User.update_category(telegram_id, category_id)
    
    # Get category info
    category = await Category.get_by_id(category_id)
    
    # Get questions for this category
    questions = await Question.get_for_category(category_id)
    
    if not questions:
        await callback.message.edit_text(
            "❌ Bu kategoriya uchun savollar mavjud emas.\n"
            "Iltimos, boshqa kategoriyani tanlang yoki keyinroq qayta urinib ko'ring."
        )
        return
    
    await state.update_data(
        category_id=category_id,
        category_name=category['name'],
        questions=questions,
        current_question_index=0,
        answers={}
    )
    
    await callback.message.edit_text(
        f"✅ Siz {category['name']} kategoriyasini tanladingiz.\n\n"
        "Endi bir nechta savollarga javob bering."
    )
    
    # Start asking questions
    await ask_next_question(callback.message, state)
    await state.set_state(UserRegistration.answering_questions)
    await callback.answer()


async def ask_next_question(message: Message, state: FSMContext):
    """Ask next question in the sequence"""
    data = await state.get_data()
    questions = data['questions']
    current_index = data['current_question_index']
    
    if current_index >= len(questions):
        # All questions answered
        await complete_registration(message, state)
        return
    
    current_question = questions[current_index]
    
    # Show question
    # Special keyboard for phone
    if current_question['type'] == 'phone':
        await message.answer(current_question['text'], reply_markup=user_kb.get_contact_keyboard())
        return

    # Choice question: fetch options and show inline keyboard
    if current_question['type'] == 'choice':
        options = await Question.get_options(current_question['id'])
        await message.answer(current_question['text'], reply_markup=user_kb.get_options_keyboard(options, current_question['id']))
        return

    # Default: remove keyboard and ask
    await message.answer(current_question['text'], reply_markup=user_kb.get_remove_keyboard())


@router.message(UserRegistration.answering_questions, F.contact)
async def process_contact(message: Message, state: FSMContext):
    """Process shared contact"""
    phone = message.contact.phone_number
    
    if not phone.startswith('+'):
        phone = '+' + phone
    
    await process_answer(message, phone, state)


@router.message(UserRegistration.answering_questions)
async def process_answer(message: Message, answer_text: str = None, state: FSMContext = None):
    """Process user answer"""
    if answer_text is None:
        answer_text = message.text
        
    if state is None:
        state = FSMContext
    
    data = await state.get_data()
    questions = data['questions']
    current_index = data['current_question_index']
    current_question = questions[current_index]
    answers = data.get('answers', {})
    
    # Validate answer
    answer_text = sanitize_input(answer_text)
    
    if current_question['type'] == 'phone':
        answer_text = format_phone(answer_text)
        if not validate_phone(answer_text):
            await message.answer(
                "❌ Telefon raqam noto'g'ri formatda!\n"
                "To'g'ri format: +998901234567\n\n"
                "Iltimos, qaytadan kiriting:",
                reply_markup=user_kb.get_contact_keyboard()
            )
            return
    
    elif current_question['type'] == 'number':
        if not validate_number(answer_text):
            await message.answer(
                "❌ Iltimos, faqat raqam kiriting!\n\n"
                "Qaytadan kiriting:"
            )
            return
    
    elif current_question['type'] == 'text':
        if not validate_text(answer_text, min_length=2):
            await message.answer(
                "❌ Javob juda qisqa!\n\n"
                "Iltimos, kamida 2 ta belgi kiriting:"
            )
            return
    
    # Save answer
    answers[current_question['id']] = answer_text
    
    # Update state
    await state.update_data(
        answers=answers,
        current_question_index=current_index + 1
    )
    
    # Ask next question
    await ask_next_question(message, state)


@router.callback_query(F.data.startswith('select_option:'), UserRegistration.answering_questions)
async def process_option_selection(callback: CallbackQuery, state: FSMContext):
    """Handle selection from choice question options"""
    # data format: select_option:{question_id}:{option_id_or_text}
    parts = callback.data.split(':', 2)
    if len(parts) < 3:
        await callback.answer('Noto\'g\'ri ma\'lumot', show_alert=True)
        return

    question_id = int(parts[1])
    option_part = parts[2]

    # Try to interpret option_part as int id first
    option_text = option_part
    try:
        opt_id = int(option_part)
        opt_row = await Question.get_option_by_id(opt_id)
        if opt_row:
            option_text = opt_row['option_text']
    except ValueError:
        # option_part is text
        option_text = option_part

    # Save into state answers
    data = await state.get_data()
    answers = data.get('answers', {})
    answers[question_id] = option_text

    # Advance question index
    current_index = data.get('current_question_index', 0)
    await state.update_data(answers=answers, current_question_index=current_index + 1)

    # Ensure we send safe text (avoid sqlite3.Row string being parsed as HTML)
    option_text_safe = escape(str(option_text))
    # Acknowledge and ask next
    await callback.message.answer(f"Siz tanladingiz: {option_text_safe}")
    await ask_next_question(callback.message, state)
    await callback.answer()


async def complete_registration(message: Message, state: FSMContext):
    """Complete user registration"""
    data = await state.get_data()
    telegram_id = message.from_user.id
    answers = data['answers']
    questions = data['questions']
    
    # Get user
    user = await User.get_by_telegram_id(telegram_id)
    user_id = user['id']
    
    # Save all answers to database
    first_name = None
    last_name = None
    phone = None
    
    for question in questions:
        q_id = question['id']
        answer = answers.get(q_id, '')
        
        # Save answer
        await Answer.create(user_id, q_id, answer)
        
        # Extract basic info
        if 'исм' in question['text'].lower() or 'ism' in question['text'].lower():
            first_name = answer
        elif 'фамил' in question['text'].lower() or 'famil' in question['text'].lower():
            last_name = answer
        elif 'телефон' in question['text'].lower() or 'telefon' in question['text'].lower():
            phone = answer
    
    # Update user profile
    if first_name and last_name and phone:
        await User.update_profile(telegram_id, first_name, last_name, phone)
    
    # Mark as completed
    await User.set_completed(telegram_id)
    
    await message.answer(
        "✅ Ro'yxatdan o'tish muvaffaqiyatli yakunlandi!\n\n"
        "Sizning ma'lumotlaringiz qabul qilindi va ko'rib chiqiladi.\n\n"
        "Ma'lumotlaringizni ko'rish uchun /info buyrug'ini yuboring.",
        reply_markup=user_kb.get_main_menu_keyboard()
    )
    
    await state.clear()


@router.message(Command('info'))
@router.message(F.text == "ℹ️ Mening ma'lumotlarim")
async def cmd_info(message: Message):
    """Show user info"""
    telegram_id = message.from_user.id
    user = await User.get_by_telegram_id(telegram_id)
    
    if not user or not user['is_completed']:
        await message.answer(
            "❌ Siz hali ro'yxatdan o'tmagansiz.\n\n"
            "Ro'yxatdan o'tish uchun /start buyrug'ini yuboring."
        )
        return
    
    # Get user answers
    answers = await Answer.get_user_answers(user['id'])
    
    # Get category
    category = await Category.get_by_id(user['category_id'])
    
    info_text = f"📁 Kategoriya: {category['name']}\n\n"
    info_text += format_user_info(dict(user), answers)
    
    await message.answer(info_text)


@router.message(F.text == "🏠 Asosiy menyu")
async def main_menu(message: Message):
    """Show main menu"""
    await message.answer(
        "🏠 Asosiy menyu\n\n"
        "Ma'lumotlaringizni ko'rish: /info",
        reply_markup=user_kb.get_main_menu_keyboard()
    )
