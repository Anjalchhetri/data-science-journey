
def clean_delivery_time(data):
    valid=[i for i in data if i is not None and i>0]
    return valid
     


