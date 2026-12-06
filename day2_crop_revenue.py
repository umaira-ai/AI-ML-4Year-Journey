crop_data = {"Paddy": 450, "Sugarcane": 820, "Banana": 310, "Coconut": 540}
price_data = {"Paddy": 2200, "Sugarcane": 3100, "Banana": 1500, "Coconut": 2800}

def calculate_revenue(tons,price_per_tons):
    revenue = tons * price_per_tons
    return revenue

total_revenue = 0

for crop,tons in crop_data.items():
    price = price_data[crop]
    crop_rev = calculate_revenue(tons,price)
    print(crop,"revenue is :",crop_rev)
    total_revenue = total_revenue + crop_rev
    
print("Total farm revenue is:", total_revenue)