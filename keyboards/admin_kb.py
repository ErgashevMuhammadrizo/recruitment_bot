from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from utils.formatters import truncate_text


def get_admin_main_menu() -> InlineKeyboardMarkup:
    """Create admin main menu keyboard"""
    builder = InlineKeyboardBuilder()
    
    builder.button(text="📁 Kategoriyalar", callback_data="admin:categories")
    builder.button(text="❓ Savollar", callback_data="admin:questions")
    builder.button(text="🔍 Filterlar", callback_data="admin:filters")
    builder.button(text="📥 Eksport (PDF)", callback_data="admin:export")
    builder.button(text="📊 Statistika", callback_data="admin:stats")
    
    builder.adjust(2)
    return builder.as_markup()


def get_category_management_keyboard(categories: list) -> InlineKeyboardMarkup:
    """Create category management keyboard"""
    builder = InlineKeyboardBuilder()
    
    for category in categories:
        status = "✅" if category['is_active'] else "❌"
        default = "🔒" if category['is_default'] else ""
        builder.button(
            text=f"{status} {category['name']} {default}",
            callback_data=f"cat_manage:{category['id']}"
        )
    
    builder.button(text="➕ Yangi kategoriya", callback_data="cat_add")
    builder.button(text="🔙 Orqaga", callback_data="admin:back")
    
    builder.adjust(1)
    return builder.as_markup()


def get_category_actions_keyboard(category_id: int, is_default: bool, is_active: bool) -> InlineKeyboardMarkup:
    """Create category actions keyboard"""
    builder = InlineKeyboardBuilder()
    
    # View questions
    builder.button(text="❓ Savollarni ko'rish", callback_data=f"cat_view_questions:{category_id}")
    
    # Toggle active/inactive
    toggle_text = "❌ O'chirish" if is_active else "✅ Yoqish"
    builder.button(text=toggle_text, callback_data=f"cat_toggle:{category_id}")
    
    # Delete (only for non-default)
    if not is_default:
        builder.button(text="🗑 O'chirish", callback_data=f"cat_delete:{category_id}")
    
    builder.button(text="🔙 Orqaga", callback_data="admin:categories")
    
    builder.adjust(1)
    return builder.as_markup()


def get_question_category_selector(categories: list, show_global: bool = True) -> InlineKeyboardMarkup:
    """Create question category selector"""
    builder = InlineKeyboardBuilder()
    
    if show_global:
        builder.button(text="🌐 Global savollar", callback_data="q_cat:global")
    
    for category in categories:
        builder.button(
            text=f"📁 {category['name']}",
            callback_data=f"q_cat:{category['id']}"
        )
    
    builder.button(text="🔙 Orqaga", callback_data="admin:back")
    builder.adjust(1)
    return builder.as_markup()


def get_question_type_keyboard() -> InlineKeyboardMarkup:
    """Create question type selector"""
    builder = InlineKeyboardBuilder()
    
    builder.button(text="📝 Matn", callback_data="q_type:text")
    builder.button(text="🔢 Raqam", callback_data="q_type:number")
    builder.button(text="📱 Telefon", callback_data="q_type:phone")
    builder.button(text="🔙 Bekor qilish", callback_data="admin:questions")
    
    builder.adjust(2)
    return builder.as_markup()


def get_required_keyboard() -> InlineKeyboardMarkup:
    """Create required/optional selector"""
    builder = InlineKeyboardBuilder()
    
    builder.button(text="✅ Majburiy", callback_data="required:yes")
    builder.button(text="❌ Ixtiyoriy", callback_data="required:no")
    
    builder.adjust(2)
    return builder.as_markup()


def get_filter_management_keyboard(filters: list, category_id: int) -> InlineKeyboardMarkup:
    """Create filter management keyboard"""
    builder = InlineKeyboardBuilder()
    
    for f in filters:
        status = "🔴" if f['is_required'] else "🟡"
        text = f"{status} {truncate_text(f['question_text'], 30)} ({f['score']} ball)"
        builder.button(text=text, callback_data=f"filter_view:{f['id']}")
    
    builder.button(text="➕ Yangi filter", callback_data=f"filter_add:{category_id}")
    builder.button(text="🔙 Orqaga", callback_data="admin:filters")
    
    builder.adjust(1)
    return builder.as_markup()


def get_filter_questions_keyboard(questions: list) -> InlineKeyboardMarkup:
    """Create filter question selector"""
    builder = InlineKeyboardBuilder()
    
    for question in questions:
        builder.button(
            text=truncate_text(question['text'], 40),
            callback_data=f"filter_q:{question['id']}"
        )
    
    builder.button(text="🔙 Bekor qilish", callback_data="admin:filters")
    builder.adjust(1)
    return builder.as_markup()


def get_question_options_keyboard(options: list, question_id: int) -> InlineKeyboardMarkup:
    """Create inline keyboard for question options (admin filter value selection)"""
    builder = InlineKeyboardBuilder()
    for opt in options:
        # opt may be sqlite3.Row or dict
        try:
            opt_id = opt['id']
            opt_text = opt['option_text']
        except Exception:
            try:
                opt_id = getattr(opt, 'id')
                opt_text = getattr(opt, 'option_text')
            except Exception:
                opt_id = None
                opt_text = str(opt)

        if opt_id is not None:
            callback = f"filter_val:{question_id}:{int(opt_id)}"
        else:
            callback = f"filter_val:{question_id}:{opt_text}"

        builder.button(text=str(opt_text), callback_data=callback)

    builder.button(text="🔙 Bekor qilish", callback_data="admin:filters")
    builder.adjust(2)
    return builder.as_markup()


def get_operator_keyboard() -> InlineKeyboardMarkup:
    """Create operator selector"""
    builder = InlineKeyboardBuilder()
    
    builder.button(text="= Teng", callback_data="op:=")
    builder.button(text="!= Teng emas", callback_data="op:!=")
    builder.button(text="> Katta", callback_data="op:>")
    builder.button(text="< Kichik", callback_data="op:<")
    builder.button(text=">= Katta yoki teng", callback_data="op:>=")
    builder.button(text="<= Kichik yoki teng", callback_data="op:<=")
    builder.button(text="📝 O'z ichiga oladi", callback_data="op:contains")
    builder.button(text="🔙 Bekor qilish", callback_data="admin:filters")
    
    builder.adjust(2)
    return builder.as_markup()


def get_filter_required_keyboard() -> InlineKeyboardMarkup:
    """Create filter required selector"""
    builder = InlineKeyboardBuilder()
    
    builder.button(text="🔴 Hard filter (majburiy)", callback_data="freq:yes")
    builder.button(text="🟡 Soft filter (ball beradi)", callback_data="freq:no")
    
    builder.adjust(1)
    return builder.as_markup()


def get_filter_actions_keyboard(filter_id: int) -> InlineKeyboardMarkup:
    """Create filter actions keyboard"""
    builder = InlineKeyboardBuilder()
    
    builder.button(text="🗑 O'chirish", callback_data=f"filter_delete:{filter_id}")
    builder.button(text="🔙 Orqaga", callback_data="admin:filters")
    
    builder.adjust(1)
    return builder.as_markup()


def get_back_button() -> InlineKeyboardMarkup:
    """Create simple back button"""
    builder = InlineKeyboardBuilder()
    builder.button(text="🔙 Orqaga", callback_data="admin:back")
    return builder.as_markup()


def get_back_to_category_keyboard(category_id: int) -> InlineKeyboardMarkup:
    """Create back to category button"""
    builder = InlineKeyboardBuilder()
    builder.button(text="🔙 Kategoriya sahifasiga", callback_data=f"cat_manage:{category_id}")
    builder.button(text="🏠 Asosiy menu", callback_data="admin:back")
    builder.adjust(1)
    return builder.as_markup()


def get_export_category_selector(categories: list) -> InlineKeyboardMarkup:
    """Create export category selector"""
    builder = InlineKeyboardBuilder()
    
    for category in categories:
        builder.button(
            text=f"📁 {category['name']}",
            callback_data=f"export_cat:{category['id']}"
        )
    
    builder.button(text="🔙 Orqaga", callback_data="admin:back")
    builder.adjust(1)
    return builder.as_markup()


def get_export_type_selector() -> InlineKeyboardMarkup:
    """Create export type selector"""
    builder = InlineKeyboardBuilder()
    
    builder.button(text="👥 Barcha nomzodlar", callback_data="export_type:all")
    builder.button(text="✅ Filtr bo'yicha", callback_data="export_type:filtered")
    builder.button(text="🔙 Orqaga", callback_data="admin:export")
    
    builder.adjust(1)
    return builder.as_markup()
