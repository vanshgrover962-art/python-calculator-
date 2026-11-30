def cla_add(val ,  val2):
  sum = (val,val2,)
  return sum
print(sum)
 
val = int(input("enter the digit:"))
val3 =(input("enter the operation:"))
val2 = int(input("enter the digit:"))
cla_add(val,val2,)
if val3 == "+":
  print(f"additon = {val+val2}")
elif val3 == "-":
  print(f"subtraction = {val-val2}")
elif val3 == "*":
   print(f"multiplication = {val*val2}")
elif val3 == "/" and val2 == 0:
  print("cannot divided by zero")
elif val3 == "%" and val2 == 0:
  print("cannot divided by zero")
elif val3 == "/":
  print(val/val2)
elif val3 == "%":
  print(val%val2)

else:
  print("invalid opertions")



