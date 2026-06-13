def withdraw_amount(balance,withdraw):
    if withdraw <= balance:
      a=balance-withdraw
      return("withdraw successful")
      return("remaining balance;",a)
    else:
      return("insufficient balance")
balance=int(input("enter account balance:"))
withdraw=int(input("enter withdrawal amount:"))
amount=withdraw_amount(balance,withdraw)
print(amount)
