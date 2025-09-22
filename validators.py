from datetime import *

def date_validate(date):    
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False
# conv_return_date = datetime.strptime(str(),"%Y-%m-%d")

