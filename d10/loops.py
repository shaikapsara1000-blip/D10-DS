#print customer names who is using UPI payment method
#print customer names who is purchasing quantity more than 1
#print customer names who is purchasing other than electronics category

for i in 'ecommerce_data':
    if i["payment_method"]=="UPI":
        print(f'{i["ravi"]}UPI') 


