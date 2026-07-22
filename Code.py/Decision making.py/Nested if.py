t,h,e = map(int,input(" Enter marks : ").split(","))
total = t+h+e
percentage = total*100/300
print(" only Marks percentage : ",percentage)
Attendence = int(input(" Enter Attendence : "))
Sports = input(" select Y/N : ")
if Attendence>=90:
    if Sports=="Y":
        print(" TOtal percentage: ",Attendence +7)
elif   Attendence>=40:
    print(" Pass ")       
else:
    print(" plse enter valid data ")    
