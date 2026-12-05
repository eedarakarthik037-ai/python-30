s=int(input("enter your salary"))
if s<=0:
    print("invalid case")
else:
    amounts=[]
    while True:
        cat=input("enter category or done")
        if cat.lower()=="done":
            break
        am=float(input("enter amount"))
        if am<0:
            print("invalid")
            continue
        amounts.append(am)
    total=sum(amounts)
    savings=s-total
    percent=(savings/s)*100
    print(f"Total Expenses: ₹{total:.2f}")  
    print(f"Net Savings: ₹{savings:.2f} ({percent:.1f}%)")
    if savings < 0:
        print("Status: Deficit! You overspent.")
    elif percent >= 40:
        print("Status: Strong Saver")
    elif percent >= 15:
        print("Status: Balanced")
    else:
        print("Status: Tight Budget")