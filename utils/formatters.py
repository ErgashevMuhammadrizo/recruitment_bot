from datetime import datetime


def format_date(dt_string: str) -> str:
    """Format datetime string"""
    try:
        dt = datetime.fromisoformat(dt_string)
        return dt.strftime('%d.%m.%Y %H:%M')
    except:
        return dt_string


def format_score(score: int) -> str:
    """Format score display"""
    return f"⭐️ {score} ball"


def format_category_name(name: str) -> str:
    """Format category name"""
    return f"📁 {name}"


def format_user_info(user_data: dict, answers: list) -> str:
    """Format user information for display"""
    info = []
    info.append(f"👤 {user_data['first_name']} {user_data['last_name']}")
    info.append(f"📱 {user_data['phone']}")
    
    if user_data.get('total_score'):
        info.append(f"\n{format_score(user_data['total_score'])}")
    
    info.append("\n📋 Javoblar:")
    
    for answer in answers:
        question_text = answer['question_text'].replace('👤 ', '').replace('📱 ', '').replace('💼 ', '').replace('🚗 ', '').replace('💻 ', '')
        info.append(f"\n❓ {question_text}")
        info.append(f"✅ {answer['answer']}")
    
    return '\n'.join(info)


def truncate_text(text: str, max_length: int = 50) -> str:
    """Truncate text to max length"""
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + '...'
