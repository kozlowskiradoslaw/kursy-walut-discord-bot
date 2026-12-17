import re
def date_format(date):
    try:
        date_list = date.split("-")
    except:
        return False
    if len(date_list[0])!=2 or len(date_list[1])!=2 or len(date_list[2])!=4 or int(date_list[0])>31 or int(date_list[1])>12 or int(date_list[2])>2027:
        return False
    else:
        return True