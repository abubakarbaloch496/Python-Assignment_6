#(A Python program that accesses list elements, displays all values, and prints numbers greater than 10.)
nums=[1,3,5,7,9,12,23,45,67,89]
print("First element:", nums[0])
print("Last element:", nums[-1])
print("All elements: ")
for i in nums:
    print(i)
print("Numbers greater than 10: ")
for j in nums:
    if j>10:
        print(j)
