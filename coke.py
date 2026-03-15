amount_due = 50
while amount_due > 0: 
    print(f"Amount due :{amount_due}")
    coin = int(input("insert_coin: "))
    if coin == 25 or coin == 10 or coin == 5:
        amount_due = amount_due - coin
if amount_due < 0:
    print(f"change_owed :{abs(amount_due)}")  
else:
    print("change_owed:0")   
