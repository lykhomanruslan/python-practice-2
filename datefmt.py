import datetime
from datetime import datetime
def localize_date(timepoint, fmt):
    if fmt=="DMY":
        formatted_date=timepoint.strftime("%d.%m.%Y")
    if fmt=="YMD":
        formatted_date=timepoint.strftime("%Y.%m.%d")
    if fmt=="MDY":
        formatted_date=timepoint.strftime("%m.%d.%Y")
    return formatted_date
    
