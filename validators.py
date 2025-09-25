from datetime import *

def date_validate(date):    
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def currency_code_validator(code):
    if len(code) == 3:
        if code.isalpha():
            return  True
    return False
