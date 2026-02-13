from aiogram.fsm.state import State, StatesGroup


class UserRegistration(StatesGroup):
    """User registration states"""
    waiting_for_category = State()
    answering_questions = State()


class AdminStates(StatesGroup):
    """Admin panel states"""
    main_menu = State()
    
    # Category management
    category_management = State()
    adding_category = State()
    
    # Question management
    question_management = State()
    selecting_question_category = State()
    entering_question_text = State()
    selecting_question_type = State()
    selecting_question_required = State()
    
    # Filter management
    filter_management = State()
    selecting_filter_category = State()
    selecting_filter_question = State()
    entering_filter_operator = State()
    entering_filter_value = State()
    entering_filter_score = State()
    selecting_filter_required = State()
    
    # Export
    selecting_export_category = State()
    selecting_export_type = State()
