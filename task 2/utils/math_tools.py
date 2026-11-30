def add(a,b):
    return a+b
def average(numbers):
    if not numbers:
        return 0
    return sum(numbers)/len(numbers)

if __name__ == "__mani__":
    print("Testing math_tools directly:")
    print("Add:",add(5,3))
    print("Average:",average([10,20,30])) 