from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder


def get_category_keyboard(categories: list) -> InlineKeyboardMarkup:
    """Create category selection keyboard"""
    builder = InlineKeyboardBuilder()
    
    for category in categories:
        builder.button(
            text=f"📁 {category['name']}",
            callback_data=f"select_category:{category['id']}"
        )
    
    builder.adjust(1)
    return builder.as_markup()


def get_contact_keyboard() -> ReplyKeyboardMarkup:
    """Create contact sharing keyboard"""
    builder = ReplyKeyboardBuilder()
    builder.button(text="📱 Telefon raqamni yuborish", request_contact=True)
    builder.adjust(1)
    return builder.as_markup(resize_keyboard=True)


def get_remove_keyboard():
    """Remove keyboard"""
    from aiogram.types import ReplyKeyboardRemove
    return ReplyKeyboardRemove()


def get_yes_no_keyboard() -> InlineKeyboardMarkup:
    """Create yes/no keyboard"""
    builder = InlineKeyboardBuilder()
    builder.button(text="✅ Ha", callback_data="yes")
    builder.button(text="❌ Yo'q", callback_data="no")
    builder.adjust(2)
    return builder.as_markup()


def get_main_menu_keyboard() -> ReplyKeyboardMarkup:
    """Create main menu keyboard"""
    builder = ReplyKeyboardBuilder()
    builder.button(text="🏠 Asosiy menyu")
    builder.button(text="ℹ️ Mening ma'lumotlarim")
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)


def get_options_keyboard(options: list, question_id: int) -> InlineKeyboardMarkup:
    """Create inline keyboard for choice options"""
    builder = InlineKeyboardBuilder()
    for opt in options:
        # opt may be sqlite3.Row, dict, or plain string
        opt_id = None
        opt_text = None
        try:
            # sqlite3.Row and dict both support mapping access
            opt_id = opt['id']
            opt_text = opt['option_text']
        except Exception:
            # fallback: try attributes
            try:
                opt_id = getattr(opt, 'id')
            except Exception:
                opt_id = None
            try:
                opt_text = getattr(opt, 'option_text')
            except Exception:
                opt_text = None

        if opt_text is None:
            opt_text = str(opt)

        # Always use numeric option id in callback_data when available
        if opt_id is not None:
            callback = f"select_option:{question_id}:{int(opt_id)}"
        else:
            # Fallback to using text (escaped/encoded later)
            callback = f"select_option:{question_id}:{opt_text}"

        builder.button(text=str(opt_text), callback_data=callback)

    # layout: two columns
    builder.adjust(2)
    return builder.as_markup()
