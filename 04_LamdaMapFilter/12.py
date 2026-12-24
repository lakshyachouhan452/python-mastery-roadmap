'''Product filtering system Hard


Create a list of products containing names, prices and categories.
- Filter products costing below ₹1,000.
- Apply a 10% discount using map().
- Sort products according to discounted prices.'''
products=[{"names":'ansh',"prices":1200,"categories":"cloth"},
{"names":'akshay',"prices":999,"categories":"rent"},
{"names":'deepak',"prices":99,"categories":"food"}]


def pric(products):
    return products['prices']<1000
a=list(filter(pric,products))
print("price lower then 1000")
print(a)

def dis(products):
    return round(0.9*products["prices"],2),products["names"]
b=list(map(dis,products))
print("discounted prices are--")
print(b)

print("Sorting after discount")
products.sort(key=dis)
for item in products:
    print(item['names'],round(item['prices']*0.9,2))