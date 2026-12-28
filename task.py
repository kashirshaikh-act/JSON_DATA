import json
from idlelib.iomenu import encoding

with open("product.json",'r', encoding="utf-8") as f:
    data = json.load(f)

output = []
a = data.get("product",{}).get("productDetails",{})
name = a.get("name")
brand_name = a.get("brandName")

links = []
for j in a.get("images"):
    if j.get("format")=="product":
        links.append(j.get("url"))
print(set(links))

for m in a.get("baseOptions"):
    for n in m.get("options",{}):
        price_data = n.get("priceData")
        price = price_data.get("value")
        discount = price_data.get("discountPercent")
        d_price = price_data.get("discountValue")
        result = {
        "Product_name":name,
        "brand_name":brand_name,
        "images": links,
        "price":price,
        "discount_percentage" : discount,
        "disount_price" : d_price

        }
output.append(result)

pdetails = {}
for x in a.get("featureData",[]):
    featurename = x.get("name")
    print(featurename)
    for y in x.get("featureValues",[]):
        pinfo = y.get("value",None)
        if featurename:
            pdetails[featurename] = pinfo 
output.append({"product_details":pdetails})


colors = []
for m in a.get("baseOptions"):
    for n in m.get("options",{}):
        colors.append(n.get("color"))
print(colors)
output.append({"colors":colors})

sizes = []
b = data.get("product",{}).get("sizeData",{})
for m in b.get("sizechart"):
    for n in m.get("brickBrandSizes",{}):
        sizes.append(n.get("sizeName"))
# print(sizes)
output.append({"sizes":sizes})
discount_codes = []

for m in a.get("potentialPromotions",{}):
    discount_codes.append({
        'code':m.get("code"),
        'description':m.get("description"),
        'maxSavingPrice':m.get("maxSavingprice")
    })
output.append({"discount_codes":discount_codes})


print(output)
with open("all_output.json","w",encoding = "utf-8") as f1:
    json.dump(output,f1,indent=4,ensure_ascii=False)