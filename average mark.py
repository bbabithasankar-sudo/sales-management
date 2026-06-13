def avg_calculation(a,b,c,d,e,f):
    d=a+b+c+d+e+f
    return d
a=int(input("Enter the mark:"))
b=int(input("Enter the mark:"))
c=int(input("Enter the mark:"))
d=int(input("Enter the mark:"))
e=int(input("Enter the mark:"))
f=int(input("Enter the mark:"))
avg=avg_calculation(a,b,c,d,e,f)
def grade_calculation(avg):
    
  if(avg>=90):
    return("O:very good")
  elif(avg>=75):
    return("A:Good")
  elif(avg>=45):
    return("B:Pass")
  else:
    return("C:Fail")
overall_grade=grade_calculation(avg)
print(overall_grade)
s6_grade=grade_calculation(f)
print(s6_grade)
