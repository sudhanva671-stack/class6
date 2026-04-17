height=(float(input("enter the height in cm:")))
weight=(float(input("enter the weight in kgs:")))

BMI=weight/(height/100)**2
print("BMI is:",BMI)

if BMI<=18.5:
    print("you are underweight")
elif BMI<=24.9:
    print("you are healthy")
elif BMI<=29.9:
    print("you are overweight")
elif BMI<=34.9:
    print("you are obese")
elif BMI<=39.9:
    print("you are slightly obese")
else:
    print("you are severly obese")

