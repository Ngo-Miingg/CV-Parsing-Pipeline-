# pipeline/sensitive_mask.py
import re

def mask_sensitive(text: str) -> str:
    # Phone VN (+84/0 + 9-10 số)
    phone_pat = r'(?:\+?84|0)[1-9]\d{8,9}'
    text = re.sub(phone_pat, '[MASKED_PHONE]', text)
    
    # Email
    email_pat = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    text = re.sub(email_pat, '[MASKED_EMAIL]', text)
    
    # Name (rough pattern: họ + tên 1-3 từ, chữ cái đầu hoa, hỗ trợ dấu VN)
    name_pat = r'(?:^|[\n\r\t\s])([A-ZĐ][a-zàáảãạăắằẳẵặâấầẩẫậèéẻẽẹêếềểễệìíỉĩịòóỏõọôốồổỗộơớờởỡợùúủũụưứừửữựỳýỷỹỵđ]+(?:\s+[A-ZĐ][a-zàáảãạăắằẳẵặâấầẩẫậèéẻẽẹêếềểễệìíỉĩịòóỏõọôốồổỗộơớờởỡợùúủũụưứừửữựỳýỷỹỵđ]+){0,3})'
    text = re.sub(name_pat, '[MASKED_NAME]', text, flags=re.MULTILINE)
    
    return text