crop_data = {"Paddy":450, 
             "Sugarcane": 820,
             "Banana":310}
crop_data["Coconut"] = 540
print(crop_data)
total_yield=0
Highest_crop=""
Highest_yield=0

for crop,yield_tons in crop_data.items():
    if yield_tons> Highest_yield:
        Highest_yield=yield_tons
        Highest_crop=crop

    print(crop,"yield is",yield_tons,"tons")
    total_yield=total_yield+yield_tons

print("Total yield of all crops",total_yield,"tons")
print("Highest yielding crop",Highest_crop,"with",Highest_yield,"tons")