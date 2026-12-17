import re
import datetime
def date_format(date):
    try:
        date_list = date.split("-")
    except:
        return False
    try:
        if any([int(date_list[0])<=0, int(date_list[1])<=0, int(date_list[2])<=0, int(date_list[2])>2027, int(date_list[1])>12, int(date_list[0])>31, len(date_list[2])!=4, len(date_list[1])!=2, len(date_list[0])!=2]):
            return False
        else:
            return True
    except:
        return False

    
def date_diff(start_date, end_date):
    try:
        if not date_format(start_date) or not date_format(end_date):
            return False

        start_date_list = start_date.split('-')
        start_year, start_month, start_day = int(start_date_list[2]), int(start_date_list[1]), int(start_date_list[0])
        start_date = datetime.date(start_year, start_month, start_day)

        end_date_list = end_date.split('-')
        end_year, end_month, end_day = int(end_date_list[2]), int(end_date_list[1]), int(end_date_list[0])
        end_date = datetime.date(end_year, end_month, end_day)

        diff = end_date-start_date
        if int(diff.days)<0 or int(diff.days)>366:
            return False
        else:
            return True
    except:
        return False
