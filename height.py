def bmi_calculation(a,b):
 
 
 c=(a*a)
 d=b/c
 print(d)
 if(d>18.5):
    return("underweight:")
 elif(d>18.6 and d<24.9):
    return("healthy weight")
 elif(d>25.0 and d<29.0):
    return("overweight")
 else:
    return("obese")
status=True
while status==True:
    print("1.need to calculate BMI:")
    print("2. No Need ")
    a=int(input("enter the option:"))
    if(a==2):
          print("THANK YOU")
          break;
    name=(input("enter name:"))
    age=int(input("enter age:"))
    a=float(input("enter  height:"))
    b=int(input("enter weight:"))
    d=bmi_calculation(a,b)
    print(d)
   
    

              
