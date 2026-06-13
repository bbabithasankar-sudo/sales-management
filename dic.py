fruits={}
while True:
 a=str(input("enter fruit name:"))
 b=float(input("enter fruit quantity:"))
 c=int(input("enter fruit price:"))
 d=b*1000
 print(d)
 data={}
 data["quantity"]=b
 data["price"]=c
 fruits[a]=data
 print(friuts)
 choice=input("Do you want continue or not (yes/no)")
 if (choice=="no"):
    break;
 print(fruits)

 print ("Name" + "      |     "+"Quantity" + "      |      "+"Amount")
 for key,value in fruits.items():
    print ("------------------------------------")
    print (key + "     |      "+str(value["quantity"]/1000 )+ "       |        "+str(value["amount"]))
