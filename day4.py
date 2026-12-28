# tax amount
# total_amount=int(input("Enter total_amount:"))
# if total_amount>1000:
#     tax_amount=total_amount*0.18
#     final_amount=total_amount+tax_amount
#     print("tax_amount",tax_amount)
#     print("final_amount to pay:",final_amount)
# else:
#     print("NO tax applied")
#     print("total_amount:",total_amount)

# bike ralley
# Himalaya=int(input("Enter speed"))
# mud=int(input("Enter speed"))
# Highway=int(input("Enter speed"))
# Avg=(Himalaya+mud+Highway)/3
# if Avg>60:
#     print("Eligible for bike ralley:")
# else:
#     print(" not Eligible for bike ralley:")

# Shopping mall
shirt=int(input("Enter shirt price:"))
pant=int(input("Enter pant price:"))
if shirt>1000 and pant>2000:
    discount=(shirt+pant)*0.2
    final_amount=(shirt+pant)-discount
    print("Discount applied and vounchers applied",discount)
    print("Final amount to pay:",final_amount)
else:
    print("No discount applied")
    print("Total amount:",shirt+pant)
