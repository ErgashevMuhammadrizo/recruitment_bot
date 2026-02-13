import re


def validate_phone(phone: str) -> bool:
    """Validate phone number format"""
    # Uzbekistan phone format: +998XXXXXXXXX
    pattern = r'^\+998\d{9}$'
    return bool(re.match(pattern, phone))


def validate_number(text: str) -> bool:
    """Validate if text is a number"""
    try:
        float(text)
        return True
    except ValueError:
        return False


def validate_text(text: str, min_length: int = 1) -> bool:
    """Validate text input"""
    return len(text.strip()) >= min_length


def format_phone(phone: str) -> str:
    """Format phone number"""
    # Remove spaces and dashes
    phone = re.sub(r'[\s-]', '', phone)
    
    # Add +998 if not present
    if not phone.startswith('+'):
        if phone.startswith('998'):
            phone = '+' + phone
        else:
            phone = '+998' + phone
    
    return phone


def sanitize_input(text: str) -> str:
    """Sanitize user input"""
    return text.strip()
