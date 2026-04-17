stress=(float(input("enter the stress level(in %):")))
happy=float(input("enter the happiness level(in %):"))

mood=happy/stress
print("mood is ",mood)
if mood<=25:
    print("you need to celebrate")
elif mood<=50:
    print("happy jolly mood")
elif mood<=75:
    print("little bit stressed")
elif mood<=100:
    print("Stressfull mood")
