from datetime import *

def date_validate(date):    
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def currency_code_validator(code):
    # lenght_success = False
    # character_success = False
    if len(code) == 3:
        # lenght_success = True
        if code.isalpha():
            # character_success = True
            return  True
        # ,lenght_success, character_success
    return False
# ,lenght_success,character_success
