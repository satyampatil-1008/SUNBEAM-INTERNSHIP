#2. Product Inventory 
#• Create a dictionary containing product names and quantities. 
#• Allow the user to purchase products. 
#• Reduce the available quantity. 
#• Display products that are out of stock. 

prod_invet={'pen':100,'pencil':150,'refill':200}


print("---- Product Inventory ----")
print(f"{prod_invet}")

print("-"*50)


name=input("Enter name of the produnct to purchase :")
qty=int(input("Enter Quantity :"))


if name=='pen':
    if qty<=100:
        prod_invet['pen']-=qty
        print("Product purhased..")
        print(f"Available Inventory left :{prod_invet}")
    else:
        print("Product out for stock for entered quantity")
        print(f"Available quantities :{prod_invet['pen']}")

elif name=='pencil':
    if qty<=150:
        prod_invet['pencil']-=qty
        print("Product purhased..")
        print(f"Available Inventory left :{prod_invet}")
    else:
        print("Product out for stock for entered quantity")
        print(f"Available quantities :{prod_invet['pencil']}")    

elif name=='refill':
    if qty<=200:
        prod_invet['refill']-=qty
        print("Product purhased..")
        print(f"Available Inventory left :{prod_invet}")
    else:
        print("Product out for stock for entered quantity")
        print(f"Available quantities :{prod_invet['refill']}")

else:
    print("Please enter Valid product..")