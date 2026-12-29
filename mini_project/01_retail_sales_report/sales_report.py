def order_total(quantity,price):
    return quantity*price

def total_sales(data):
    total_revenue=0
    for i in data:
        if i["status"] == "completed":
            quantity= i["quantity"]
            price= i["price"]
            total_revenue+=order_total(quantity,price)
          
    return total_revenue
orders = [
    {"product": "Rice", "quantity": 2, "price": 300, "status": "completed"},
    {"product": "Milk", "quantity": 3, "price": 90, "status": "completed"},
    {"product": "Sugar", "quantity": 2, "price": 100, "status": "cancelled"},
    {"product": "Oil", "quantity": 1, "price": 250, "status": "completed"},
    {"product": "Rice", "quantity": 1, "price": 300, "status": "completed"}
]

def count_orders(data):
    completed=0
    cancelled=0
    for i in data:
        if i["status"] == "completed":
            completed+=1
        elif i["status"] == "cancelled":
            cancelled+=1
    return completed,cancelled


def average_order(data):
    revenue=total_sales(data)
    completed,cancelled=count_orders(data)
    if completed == 0:
        return None
    aov=revenue/completed
    return aov


def sales_report(data):
    sales=total_sales(data)
    completed,cancelled=count_orders(data)
    avg=average_order(data)
    return sales,completed,cancelled,avg

sales,completed,cancelled,avg=sales_report(orders)
print("=================DAILY SALES REPORT===============")
print("total sale is: Rs.", sales)
print("completed orders is:", completed)
print("cancelled order is:", cancelled)

if avg is None:
    print("Average Order Value :N/A")
else:
    print("Average Order Value is:Rs. ", avg)

print("==================================================")