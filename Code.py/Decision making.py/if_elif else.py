# Wap for electricity bill
units = int(input("Enter units : "))
if units>=1 and units<=100:
    bill = units*6
    print(" Total rupees : ",bill)
elif  units>=101 and units<=200:
      bill = 100*6+(units-100)*8
      print(" Total rupees : ",bill)
elif  units>=201 and units<=300:
      bill = 100*6+100*8+(units-200)*10
      print(" Total rupees : ",bill)
elif  units>=301 and units<=400: 
          bill =   100*6+100*8+100*10+(units-300)*12
          print(" Total rupees : ",bill)
else:
       print(" enter valid data ")
           
