# rama_height=1.3
# raja_height=1.7
# if rama_height > raja_height:
#     print("rama is taller")
# else:
#     print("raja is taller")


# Discount program
# total =float(input("Enter total:"))
# if total>=1000:
#     discount=total*0.1
#     final_amount=total-discount
#     print("Discount applied:",discount)
#     print("Final amount to pay:",final_amount)
# else:
#     print("No discount applied")
#     print("Total amount:",total)

# cloud bill program
cpu_hours=int(input("CPU hours:"))
storage=int(input("Storage gb:"))
data_transfer=int(input("transfer gb:"))
cpu_cost=cpu_hours*5
storage_cost=storage*2
data_transfer_cost=data_transfer*1
total_amount=cpu_cost+storage_cost+data_transfer_cost
if cpu_hours>100:
    print(total_amount+500)
else:
    print(total_amount)