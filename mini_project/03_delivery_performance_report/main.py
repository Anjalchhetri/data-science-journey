from delivery_tools import cleaning,analytics
delivery_times = [35, 42, -5, None, 28, 50, 0, 31]

clean_delivery_time=cleaning.clean_delivery_time(delivery_times)
average_delivery_time=analytics.average_delivery_time(clean_delivery_time)
delayed_time=analytics.delayed_delivery_time(clean_delivery_time)
print("clean delivey time",clean_delivery_time)
print("average delivey time",average_delivery_time)
print("total record",len(delivery_times))
print("total valid record",len(clean_delivery_time))
print("total invalid delivery time", len(delivery_times) - len(clean_delivery_time))
print("fastest delivery time", min(clean_delivery_time))
print("slowest delivery time", max(clean_delivery_time))
print("delayed delivery time",delayed_time)
