def add(a, b):
    return a + b

def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

if __name__ == "__main__":
    sum_result = add(10, 20)
    avg_result = average([10, 20, 30, 40])
    
    print(f"Addition: {sum_result}")
    print(f"Average: {avg_result}")
