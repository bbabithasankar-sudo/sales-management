def  fruit_sale(c,b):
    total=(b/1000*c)
    return total
a=input("enter fruit name:")
b=int(input("enter wanted quantity(kg)(gram):"))
c=int(input("enter price per kg:"))
d=fruit_sale(c,b)
print(d)
