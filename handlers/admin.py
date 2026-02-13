from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from models import Category, Question, Filter, User, Answer
from states import AdminStates
from keyboards import admin_kb
from services.filter_engine import FilterEngine
from services.pdf_generator import PDFGenerator
from utils.formatters import format_user_info, format_date
import config

router = Router()


def is_admin(user_id: int) -> bool:
    """Check if user is admin"""
    return user_id in config.ADMIN_IDS


@router.message(Command('admin'))
async def cmd_admin(message: Message, state: FSMContext):
    """Admin panel"""
    if not is_admin(message.from_user.id):
        await message.answer("❌ Sizda admin huquqi yo'q!")
        return
    
    await message.answer(
        "👨‍💼 <b>Admin Panel</b>\n\n"
        "Quyidagi bo'limlardan birini tanlang:",
        reply_markup=admin_kb.get_admin_main_menu(),
        parse_mode='HTML'
    )
    await state.set_state(AdminStates.main_menu)


# ==================== CATEGORY MANAGEMENT ====================

@router.callback_query(F.data == 'admin:categories')
async def show_categories(callback: CallbackQuery, state: FSMContext):
    """Show categories management"""
    if not is_admin(callback.from_user.id):
        await callback.answer("❌ Sizda admin huquqi yo'q!", show_alert=True)
        return
    
    categories = await Category.get_all()
    
    await callback.message.edit_text(
        "📁 <b>Kategoriyalar boshqaruvi</b>\n\n"
        "Kategoriyani tanlang yoki yangi qo'shing:\n\n"
        "✅ - Aktiv\n"
        "❌ - Faol emas\n"
        "🔒 - Default (o'chirib bo'lmaydi)",
        reply_markup=admin_kb.get_category_management_keyboard(categories),
        parse_mode='HTML'
    )
    await state.set_state(AdminStates.category_management)
    await callback.answer()


@router.callback_query(F.data.startswith('cat_manage:'), AdminStates.category_management)
async def manage_category(callback: CallbackQuery):
    """Show category actions"""
    category_id = int(callback.data.split(':')[1])
    category = await Category.get_by_id(category_id)
    
    if not category:
        await callback.answer("❌ Kategoriya topilmadi!", show_alert=True)
        return
    
    # Get questions count for this category
    questions = await Question.get_for_category(category_id)
    questions_count = len(questions)
    
    status = "✅ Aktiv" if category['is_active'] else "❌ Faol emas"
    default_text = "\n🔒 Bu default kategoriya (o'chirib bo'lmaydi)" if category['is_default'] else ""
    
    await callback.message.edit_text(
        f"📁 <b>{category['name']}</b>\n\n"
        f"Status: {status}{default_text}\n"
        f"❓ Savollar soni: {questions_count}\n\n"
        "Kerakli amalni tanlang:",
        reply_markup=admin_kb.get_category_actions_keyboard(
            category_id,
            category['is_default'],
            category['is_active']
        ),
        parse_mode='HTML'
    )
    await callback.answer()


@router.callback_query(F.data.startswith('cat_view_questions:'))
async def view_category_questions(callback: CallbackQuery):
    """View all questions in a category"""
    category_id = int(callback.data.split(':')[1])
    category = await Category.get_by_id(category_id)
    
    if not category:
        await callback.answer("❌ Kategoriya topilmadi!", show_alert=True)
        return
    
    # Get all questions for this category
    questions = await Question.get_for_category(category_id)
    
    if not questions:
        await callback.message.edit_text(
            f"📁 <b>{category['name']}</b>\n\n"
            f"❌ Bu kategoriyada hali savollar yo'q.",
            reply_markup=admin_kb.get_back_to_category_keyboard(category_id),
            parse_mode='HTML'
        )
        await callback.answer()
        return
    
    # Group questions by type
    global_questions = [q for q in questions if q['is_global']]
    category_questions = [q for q in questions if not q['is_global']]
    
    text = f"📁 <b>{category['name']}</b>\n\n"
    text += f"📊 Jami savollar: {len(questions)}\n\n"
    
    if global_questions:
        text += "🌐 <b>Global savollar:</b>\n"
        for idx, q in enumerate(global_questions, 1):
            req_mark = "✅" if q['required'] else "❌"
            q_type = {"text": "📝", "number": "🔢", "phone": "📱"}.get(q['type'], "❓")
            text += f"{idx}. {q_type} {req_mark} {q['text']}\n"
        text += "\n"
    
    if category_questions:
        text += f"📁 <b>{category['name']} maxsus savollari:</b>\n"
        for idx, q in enumerate(category_questions, 1):
            req_mark = "✅" if q['required'] else "❌"
            q_type = {"text": "📝", "number": "🔢", "phone": "📱"}.get(q['type'], "❓")
            text += f"{idx}. {q_type} {req_mark} {q['text']}\n"
    
    text += "\n\n<i>✅ - Majburiy\n❌ - Ixtiyoriy</i>"
    
    await callback.message.edit_text(
        text,
        reply_markup=admin_kb.get_back_to_category_keyboard(category_id),
        parse_mode='HTML'
    )
    await callback.answer()


@router.callback_query(F.data.startswith('cat_toggle:'))
async def toggle_category(callback: CallbackQuery):
    """Toggle category active status"""
    category_id = int(callback.data.split(':')[1])
    
    await Category.toggle_active(category_id)
    
    category = await Category.get_by_id(category_id)
    status = "faollashtirildi" if category['is_active'] else "o'chirildi"
    
    await callback.answer(f"✅ Kategoriya {status}!", show_alert=True)
    
    # Refresh categories list
    categories = await Category.get_all()
    await callback.message.edit_text(
        "📁 <b>Kategoriyalar boshqaruvi</b>\n\n"
        "Kategoriyani tanlang yoki yangi qo'shing:\n\n"
        "✅ - Aktiv\n"
        "❌ - Faol emas\n"
        "🔒 - Default (o'chirib bo'lmaydi)",
        reply_markup=admin_kb.get_category_management_keyboard(categories),
        parse_mode='HTML'
    )


@router.callback_query(F.data.startswith('cat_delete:'))
async def delete_category(callback: CallbackQuery):
    """Delete category"""
    category_id = int(callback.data.split(':')[1])
    
    category = await Category.get_by_id(category_id)
    
    if category['is_default']:
        await callback.answer("❌ Default kategoriyani o'chirib bo'lmaydi!", show_alert=True)
        return
    
    await Category.delete(category_id)
    await callback.answer("✅ Kategoriya o'chirildi!", show_alert=True)
    
    # Refresh categories list
    categories = await Category.get_all()
    await callback.message.edit_text(
        "📁 <b>Kategoriyalar boshqaruvi</b>\n\n"
        "Kategoriyani tanlang yoki yangi qo'shing:\n\n"
        "✅ - Aktiv\n"
        "❌ - Faol emas\n"
        "🔒 - Default (o'chirib bo'lmaydi)",
        reply_markup=admin_kb.get_category_management_keyboard(categories),
        parse_mode='HTML'
    )


@router.callback_query(F.data == 'cat_add', AdminStates.category_management)
async def add_category_start(callback: CallbackQuery, state: FSMContext):
    """Start adding new category"""
    await callback.message.edit_text(
        "➕ <b>Yangi kategoriya qo'shish</b>\n\n"
        "Kategoriya nomini kiriting:",
        parse_mode='HTML'
    )
    await state.set_state(AdminStates.adding_category)
    await callback.answer()


@router.message(AdminStates.adding_category)
async def add_category_finish(message: Message, state: FSMContext):
    """Finish adding category"""
    category_name = message.text.strip()
    
    if len(category_name) < 2:
        await message.answer("❌ Kategoriya nomi juda qisqa! Kamida 2 ta belgi kiriting.")
        return
    
    # Check if exists
    existing = await Category.get_by_name(category_name)
    if existing:
        await message.answer("❌ Bu nomli kategoriya allaqachon mavjud!")
        return
    
    # Create category
    await Category.create(category_name)
    
    await message.answer(f"✅ '{category_name}' kategoriyasi qo'shildi!")
    
    # Show categories list
    categories = await Category.get_all()
    await message.answer(
        "📁 <b>Kategoriyalar boshqaruvi</b>\n\n"
        "Kategoriyani tanlang yoki yangi qo'shing:\n\n"
        "✅ - Aktiv\n"
        "❌ - Faol emas\n"
        "🔒 - Default (o'chirib bo'lmaydi)",
        reply_markup=admin_kb.get_category_management_keyboard(categories),
        parse_mode='HTML'
    )
    await state.set_state(AdminStates.category_management)


# ==================== QUESTION MANAGEMENT ====================

@router.callback_query(F.data == 'admin:questions')
async def show_questions(callback: CallbackQuery, state: FSMContext):
    """Show questions management"""
    if not is_admin(callback.from_user.id):
        await callback.answer("❌ Sizda admin huquqi yo'q!", show_alert=True)
        return
    
    categories = await Category.get_all_active()
    
    await callback.message.edit_text(
        "❓ <b>Savollar boshqaruvi</b>\n\n"
        "Qaysi kategoriya uchun savol qo'shmoqchisiz?",
        reply_markup=admin_kb.get_question_category_selector(categories),
        parse_mode='HTML'
    )
    await state.set_state(AdminStates.question_management)
    await callback.answer()


@router.callback_query(F.data.startswith('q_cat:'), AdminStates.question_management)
async def select_question_category(callback: CallbackQuery, state: FSMContext):
    """Select category for question"""
    cat_value = callback.data.split(':')[1]
    
    if cat_value == 'global':
        category_id = None
        category_name = "Global savollar"
    else:
        category_id = int(cat_value)
        category = await Category.get_by_id(category_id)
        category_name = category['name']
    
    await state.update_data(question_category_id=category_id, question_category_name=category_name)
    
    await callback.message.edit_text(
        f"➕ <b>Yangi savol qo'shish</b>\n"
        f"Kategoriya: {category_name}\n\n"
        "Savol matnini kiriting:",
        parse_mode='HTML'
    )
    await state.set_state(AdminStates.entering_question_text)
    await callback.answer()


@router.message(AdminStates.entering_question_text)
async def enter_question_text(message: Message, state: FSMContext):
    """Enter question text"""
    question_text = message.text.strip()
    
    if len(question_text) < 5:
        await message.answer("❌ Savol matni juda qisqa! Kamida 5 ta belgi kiriting.")
        return
    
    await state.update_data(question_text=question_text)
    
    await message.answer(
        "Savol turini tanlang:",
        reply_markup=admin_kb.get_question_type_keyboard()
    )
    await state.set_state(AdminStates.selecting_question_type)


@router.callback_query(F.data.startswith('q_type:'), AdminStates.selecting_question_type)
async def select_question_type(callback: CallbackQuery, state: FSMContext):
    """Select question type"""
    q_type = callback.data.split(':')[1]
    
    await state.update_data(question_type=q_type)
    
    await callback.message.edit_text(
        "Savol majburiymi?",
        reply_markup=admin_kb.get_required_keyboard()
    )
    await state.set_state(AdminStates.selecting_question_required)
    await callback.answer()


@router.callback_query(F.data.startswith('required:'), AdminStates.selecting_question_required)
async def select_question_required(callback: CallbackQuery, state: FSMContext):
    """Select if question is required"""
    required = callback.data.split(':')[1] == 'yes'
    
    data = await state.get_data()
    
    # Get max order
    questions = await Question.get_all_by_category(data.get('question_category_id'))
    max_order = max([q['order'] for q in questions], default=0) if questions else 0
    
    # Create question
    await Question.create(
        text=data['question_text'],
        q_type=data['question_type'],
        required=required,
        is_global=(data['question_category_id'] is None),
        category_id=data['question_category_id'],
        order=max_order + 1
    )
    
    await callback.message.edit_text(
        f"✅ Savol qo'shildi!\n\n"
        f"Kategoriya: {data['question_category_name']}\n"
        f"Savol: {data['question_text']}\n"
        f"Turi: {config.QUESTION_TYPES.get(data['question_type'])}\n"
        f"Majburiy: {'Ha' if required else 'Yo`q'}"
    )
    
    # Back to questions menu
    categories = await Category.get_all_active()
    await callback.message.answer(
        "❓ <b>Savollar boshqaruvi</b>\n\n"
        "Qaysi kategoriya uchun savol qo'shmoqchisiz?",
        reply_markup=admin_kb.get_question_category_selector(categories),
        parse_mode='HTML'
    )
    await state.set_state(AdminStates.question_management)
    await callback.answer()


# ==================== FILTER MANAGEMENT ====================

@router.callback_query(F.data == 'admin:filters')
async def show_filters(callback: CallbackQuery, state: FSMContext):
    """Show filters management"""
    if not is_admin(callback.from_user.id):
        await callback.answer("❌ Sizda admin huquqi yo'q!", show_alert=True)
        return
    
    categories = await Category.get_all_active()
    
    await callback.message.edit_text(
        "🔍 <b>Filterlar boshqaruvi</b>\n\n"
        "Qaysi kategoriya filterlarini ko'rmoqchisiz?",
        reply_markup=admin_kb.get_question_category_selector(categories, show_global=False),
        parse_mode='HTML'
    )
    await state.set_state(AdminStates.filter_management)
    await callback.answer()


@router.callback_query(F.data.startswith('q_cat:'), AdminStates.filter_management)
async def select_filter_category(callback: CallbackQuery, state: FSMContext):
    """Select category for filters"""
    category_id = int(callback.data.split(':')[1])
    category = await Category.get_by_id(category_id)
    
    filters = await Filter.get_by_category(category_id)
    
    await state.update_data(filter_category_id=category_id)
    
    text = f"🔍 <b>Filterlar - {category['name']}</b>\n\n"
    if filters:
        text += "Mavjud filterlar:\n\n"
        text += "🔴 - Hard filter (majburiy)\n"
        text += "🟡 - Soft filter (ball beradi)\n"
    else:
        text += "❌ Hali filterlar qo'shilmagan."
    
    await callback.message.edit_text(
        text,
        reply_markup=admin_kb.get_filter_management_keyboard(filters, category_id),
        parse_mode='HTML'
    )
    await callback.answer()


@router.callback_query(F.data.startswith('filter_add:'))
async def add_filter_start(callback: CallbackQuery, state: FSMContext):
    """Start adding new filter"""
    category_id = int(callback.data.split(':')[1])
    
    # Get questions for this category
    questions = await Question.get_for_category(category_id)
    
    if not questions:
        await callback.answer("❌ Bu kategoriya uchun savollar mavjud emas!", show_alert=True)
        return
    
    await state.update_data(filter_category_id=category_id)
    
    await callback.message.edit_text(
        "🔍 <b>Yangi filter qo'shish</b>\n\n"
        "Qaysi savol bo'yicha filter qo'shmoqchisiz?",
        reply_markup=admin_kb.get_filter_questions_keyboard(questions),
        parse_mode='HTML'
    )
    await state.set_state(AdminStates.selecting_filter_question)
    await callback.answer()


@router.callback_query(F.data.startswith('filter_q:'), AdminStates.selecting_filter_question)
async def select_filter_question(callback: CallbackQuery, state: FSMContext):
    """Select question for filter"""
    question_id = int(callback.data.split(':')[1])
    question = await Question.get_by_id(question_id)
    
    await state.update_data(filter_question_id=question_id)

    # If the question is a choice, let admin pick an option as the filter value
    if question['type'] == 'choice':
        options = await Question.get_options(question_id)
        await callback.message.edit_text(
            f"🔍 <b>Yangi filter</b>\n\n"
            f"Savol: {question['text']}\n\n"
            "Qiymatni tanlang:",
            reply_markup=admin_kb.get_question_options_keyboard(options, question_id),
            parse_mode='HTML'
        )
        # Next expected input will be filter value via callback
        await state.set_state(AdminStates.entering_filter_value)
        await callback.answer()
        return

    # Non-choice questions proceed to operator selection
    await callback.message.edit_text(
        f"🔍 <b>Yangi filter</b>\n\n"
        f"Savol: {question['text']}\n\n"
        "Operatorni tanlang:",
        reply_markup=admin_kb.get_operator_keyboard(),
        parse_mode='HTML'
    )
    await state.set_state(AdminStates.entering_filter_operator)
    await callback.answer()


@router.callback_query(F.data.startswith('op:'), AdminStates.entering_filter_operator)
async def select_operator(callback: CallbackQuery, state: FSMContext):
    """Select filter operator"""
    operator = callback.data.split(':')[1]
    
    await state.update_data(filter_operator=operator)
    
    await callback.message.edit_text(
        f"🔍 <b>Yangi filter</b>\n\n"
        f"Operator: {config.OPERATORS.get(operator)}\n\n"
        "Qiymatni kiriting:"
    )
    await state.set_state(AdminStates.entering_filter_value)
    await callback.answer()


@router.callback_query(F.data.startswith('filter_val:'), AdminStates.entering_filter_value)
async def select_filter_value_callback(callback: CallbackQuery, state: FSMContext):
    """Admin selected a value option for choice question"""
    # data format: filter_val:{question_id}:{option_id_or_text}
    parts = callback.data.split(':', 2)
    if len(parts) < 3:
        await callback.answer("Noto'g'ri ma'lumot", show_alert=True)
        return

    question_id = int(parts[1])
    option_part = parts[2]

    # Try to resolve option id to text
    value_text = option_part
    try:
        opt_id = int(option_part)
        opt_row = await Question.get_option_by_id(opt_id)
        if opt_row:
            value_text = opt_row['option_text']
    except ValueError:
        value_text = option_part

    # For choice questions default operator is exact match
    await state.update_data(filter_value=value_text, filter_operator='=')

    await callback.message.edit_text(
        f"🔍 <b>Yangi filter</b>\n\n"
        f"Qiymat: {value_text}\n"
        f"\nOperator: {config.OPERATORS.get('=')}\n\n"
        "Necha ball bermoqchisiz? (0 dan 100 gacha)\n\n"
        "Masalan: 10",
        parse_mode='HTML'
    )

    await state.set_state(AdminStates.entering_filter_score)
    await callback.answer()


@router.message(AdminStates.entering_filter_value)
async def enter_filter_value(message: Message, state: FSMContext):
    """Enter filter value"""
    value = message.text.strip()
    
    await state.update_data(filter_value=value)
    
    await message.answer(
        "Necha ball bermoqchisiz? (0 dan 100 gacha)\n\n"
        "Masalan: 10"
    )
    await state.set_state(AdminStates.entering_filter_score)


@router.message(AdminStates.entering_filter_score)
async def enter_filter_score(message: Message, state: FSMContext):
    """Enter filter score"""
    try:
        score = int(message.text.strip())
        if score < 0 or score > 100:
            raise ValueError
    except ValueError:
        await message.answer("❌ Noto'g'ri qiymat! 0 dan 100 gacha raqam kiriting.")
        return
    
    await state.update_data(filter_score=score)
    
    await message.answer(
        "Filter turini tanlang:",
        reply_markup=admin_kb.get_filter_required_keyboard()
    )
    await state.set_state(AdminStates.selecting_filter_required)


@router.callback_query(F.data.startswith('freq:'), AdminStates.selecting_filter_required)
async def select_filter_required(callback: CallbackQuery, state: FSMContext):
    """Select if filter is required (hard/soft)"""
    is_required = callback.data.split(':')[1] == 'yes'
    
    data = await state.get_data()
    
    # Create filter
    await Filter.create(
        category_id=data['filter_category_id'],
        question_id=data['filter_question_id'],
        operator=data['filter_operator'],
        value=data['filter_value'],
        score=data['filter_score'],
        is_required=is_required
    )
    
    question = await Question.get_by_id(data['filter_question_id'])
    
    await callback.message.edit_text(
        f"✅ Filter qo'shildi!\n\n"
        f"Savol: {question['text']}\n"
        f"Operator: {config.OPERATORS.get(data['filter_operator'])}\n"
        f"Qiymat: {data['filter_value']}\n"
        f"Ball: {data['filter_score']}\n"
        f"Turi: {'🔴 Hard filter' if is_required else '🟡 Soft filter'}"
    )
    
    # Show filters list
    filters = await Filter.get_by_category(data['filter_category_id'])
    category = await Category.get_by_id(data['filter_category_id'])
    
    text = f"🔍 <b>Filterlar - {category['name']}</b>\n\n"
    text += "Mavjud filterlar:\n\n"
    text += "🔴 - Hard filter (majburiy)\n"
    text += "🟡 - Soft filter (ball beradi)\n"
    
    await callback.message.answer(
        text,
        reply_markup=admin_kb.get_filter_management_keyboard(filters, data['filter_category_id']),
        parse_mode='HTML'
    )
    await state.set_state(AdminStates.filter_management)
    await callback.answer()


@router.callback_query(F.data.startswith('filter_view:'))
async def view_filter(callback: CallbackQuery):
    """View filter details"""
    filter_id = int(callback.data.split(':')[1])
    f = await Filter.get_by_id(filter_id)
    
    if not f:
        await callback.answer("❌ Filter topilmadi!", show_alert=True)
        return
    
    question = await Question.get_by_id(f['question_id'])
    
    text = (
        f"🔍 <b>Filter tafsilotlari</b>\n\n"
        f"Savol: {question['text']}\n"
        f"Operator: {config.OPERATORS.get(f['operator'])}\n"
        f"Qiymat: {f['value']}\n"
        f"Ball: {f['score']}\n"
        f"Turi: {'🔴 Hard filter' if f['is_required'] else '🟡 Soft filter'}\n"
    )
    
    await callback.message.edit_text(
        text,
        reply_markup=admin_kb.get_filter_actions_keyboard(filter_id),
        parse_mode='HTML'
    )
    await callback.answer()


@router.callback_query(F.data.startswith('filter_delete:'))
async def delete_filter(callback: CallbackQuery, state: FSMContext):
    """Delete filter"""
    filter_id = int(callback.data.split(':')[1])
    f = await Filter.get_by_id(filter_id)
    category_id = f['category_id']
    
    await Filter.delete(filter_id)
    await callback.answer("✅ Filter o'chirildi!", show_alert=True)
    
    # Show filters list
    filters = await Filter.get_by_category(category_id)
    category = await Category.get_by_id(category_id)
    
    text = f"🔍 <b>Filterlar - {category['name']}</b>\n\n"
    if filters:
        text += "Mavjud filterlar:\n\n"
        text += "🔴 - Hard filter (majburiy)\n"
        text += "🟡 - Soft filter (ball beradi)\n"
    else:
        text += "❌ Hali filterlar qo'shilmagan."
    
    await callback.message.edit_text(
        text,
        reply_markup=admin_kb.get_filter_management_keyboard(filters, category_id),
        parse_mode='HTML'
    )


# ==================== EXPORT ====================

@router.callback_query(F.data == 'admin:export')
async def show_export(callback: CallbackQuery, state: FSMContext):
    """Show export menu"""
    if not is_admin(callback.from_user.id):
        await callback.answer("❌ Sizda admin huquqi yo'q!", show_alert=True)
        return
    
    categories = await Category.get_all_active()
    
    await callback.message.edit_text(
        "📥 <b>PDF Eksport</b>\n\n"
        "Qaysi kategoriya nomzodlarini yuklab olmoqchisiz?",
        reply_markup=admin_kb.get_export_category_selector(categories),
        parse_mode='HTML'
    )
    await state.set_state(AdminStates.selecting_export_category)
    await callback.answer()


@router.callback_query(F.data.startswith('export_cat:'), AdminStates.selecting_export_category)
async def select_export_category(callback: CallbackQuery, state: FSMContext):
    """Select category and choose export type"""
    category_id = int(callback.data.split(':')[1])
    category = await Category.get_by_id(category_id)
    
    await state.update_data(export_category_id=category_id, export_category_name=category['name'])
    
    await callback.message.edit_text(
        f"📥 <b>PDF Eksport - {category['name']}</b>\n\n"
        "Qanday nomzodlarni yuklab olmoqchisiz?",
        reply_markup=admin_kb.get_export_type_selector(),
        parse_mode='HTML'
    )
    await state.set_state(AdminStates.selecting_export_type)
    await callback.answer()


@router.callback_query(F.data.startswith('export_type:'), AdminStates.selecting_export_type)
async def export_by_type(callback: CallbackQuery, state: FSMContext):
    """Export candidates based on selected type"""
    export_type = callback.data.split(':')[1]
    data = await state.get_data()
    category_id = data['export_category_id']
    category_name = data['export_category_name']
    
    await callback.message.edit_text(
        f"⏳ PDF yaratilmoqda...\n\n"
        f"Kategoriya: {category_name}"
    )
    
    candidates = []
    title_suffix = ""
    
    if export_type == 'all':
        # Get all candidates (without filter)
        raw_candidates = await User.get_by_category(category_id, completed_only=True)
        title_suffix = " (Barcha nomzodlar)"

        candidates = []

        for row in raw_candidates:
            candidate = dict(row)  # 🔥 Row → dict

            answers = await Answer.get_user_answers(candidate["id"])
            candidate["answers"] = answers

            candidates.append(candidate)
            
    elif export_type == 'filtered':
        # Get filtered candidates with answers
        candidates = await FilterEngine.get_candidates_with_answers(category_id)
        title_suffix = " (Filtr bo'yicha)"
    
    if not candidates:
        await callback.message.edit_text(
            f"❌ {category_name} kategoriyasida nomzodlar topilmadi!",
            reply_markup=admin_kb.get_back_button()
        )
        await callback.answer()
        return
    
    # Generate PDF
    try:
        pdf_path = await PDFGenerator.generate_report(candidates, category_name + title_suffix)
        
        # Send PDF
        from aiogram.types import FSInputFile
        pdf_file = FSInputFile(pdf_path)
        
        await callback.message.answer_document(
            pdf_file,
            caption=f"📊 <b>{category_name}{title_suffix}</b>\n\n"
                   f"Jami nomzodlar: {len(candidates)}\n"
                   f"Sana: {format_date(str(callback.message.date))}",
            parse_mode='HTML'
        )
        
        await callback.message.edit_text(
            f"✅ PDF muvaffaqiyatli yaratildi!\n\n"
            f"Kategoriya: {category_name}\n"
            f"Tur: {title_suffix}\n"
            f"Nomzodlar soni: {len(candidates)}",
            reply_markup=admin_kb.get_back_button()
        )
        
    except Exception as e:
        await callback.message.edit_text(
            f"❌ Xatolik yuz berdi: {str(e)}",
            reply_markup=admin_kb.get_back_button()
        )
    
    await callback.answer()


# Old export handler - remove these
# @router.callback_query(F.data.startswith('q_cat:'), AdminStates.selecting_export_category)
# async def export_category(callback: CallbackQuery, state: FSMContext):



# ==================== STATISTICS ====================

@router.callback_query(F.data == 'admin:stats')
async def show_stats(callback: CallbackQuery):
    """Show statistics"""
    if not is_admin(callback.from_user.id):
        await callback.answer("❌ Sizda admin huquqi yo'q!", show_alert=True)
        return
    
    categories = await Category.get_all()
    
    text = "📊 <b>Statistika</b>\n\n"
    
    for category in categories:
        users = await User.get_by_category(category['id'], completed_only=False)
        completed = await User.get_by_category(category['id'], completed_only=True)
        
        status = "✅" if category['is_active'] else "❌"
        text += f"{status} <b>{category['name']}</b>\n"
        text += f"   Jami: {len(users)}\n"
        text += f"   Tugallangan: {len(completed)}\n\n"
    
    await callback.message.edit_text(
        text,
        reply_markup=admin_kb.get_back_button(),
        parse_mode='HTML'
    )
    await callback.answer()


# ==================== NAVIGATION ====================

@router.callback_query(F.data == 'admin:back')
async def admin_back(callback: CallbackQuery, state: FSMContext):
    """Back to admin main menu"""
    await callback.message.edit_text(
        "👨‍💼 <b>Admin Panel</b>\n\n"
        "Quyidagi bo'limlardan birini tanlang:",
        reply_markup=admin_kb.get_admin_main_menu(),
        parse_mode='HTML'
    )
    await state.set_state(AdminStates.main_menu)
    await callback.answer()
