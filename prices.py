prices=[500,1200,800,2500,300]

def apply_discount(price, discount=10):
  return price-(price*discount/100)

print("Apply Discount:",apply_discount(1000))
print("Apply 25% Discount:",apply_discount(1000,25))

def total(*args):
  return sum(args)

print("Total:",total(5,10,15))


def describe(**kwargs):
  for key,value in kwargs.items():
    print(key,":",value)

print("Description:")
describe(name="Laptop",price=2500,brand="HP") 

above_1000=[p for p in prices if p > 1000]

print("Above 1000:",above_1000)

with_gst=list(map(lambda p:round(p*1.18,2),prices))

print("With GST:",with_gst)

below_1000=list(filter(lambda p:p<1000,prices))

print("Below 1000:",below_1000)