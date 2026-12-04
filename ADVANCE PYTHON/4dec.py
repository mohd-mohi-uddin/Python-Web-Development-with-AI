in_stock = {"laptop","mouse","keyboard","monitor"}
out_of_stock = {"printer","webcam"}

in_stock.add("printer")
out_of_stock.remove("printer")
in_stock.add("tablet")

in_stock.remove("monitor")
out_of_stock.add("monitor")

available_stock = in_stock.symmetric_difference(out_of_stock)

print(available_stock)



#Restaurant Menu Management:

regular = {"pizza","burger","salad","pasta"}
weekend = {"steak","salmon","pasta","wine"}

common_items = regular.intersection(weekend)

weekend_specials = weekend - regular

regular.add("dessert")
weekend.add("dessert")

regular.discard("burger")

print("regular items:",regular)
print("weekend items:",weekend)
print("common items:",common_items)
print("weekend specials:",weekend_specials)
 

