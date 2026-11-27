def check_eligibility(age , weight) :
    if age>=18 and age<=65 and weight>=50 :
        print("eligible")
    else:
        print("not eligible")
age=int(input("enter the age:"))
weight=float(input("enter the weight:"))
result = check_eligibility(age,weight)

print("eligibility:",result)