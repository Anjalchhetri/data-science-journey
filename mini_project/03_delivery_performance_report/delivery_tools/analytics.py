from statistics import mean

def average_delivery_time(data):
    return mean(data)
def delayed_delivery_time(data):
    delayed=[i for i in data if i>40]
    return len(delayed)


   