# program to add two or more number
count = int(input("How many numbers do you want to add? "))
Total = 0

# loop to collect numbers
for i in range(count):
    num = float(input(f"Enter number {i+1}: "))
    Total += num
    
    print("The sum is :",  {Total})3