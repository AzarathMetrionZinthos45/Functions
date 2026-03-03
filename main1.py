def absolute_value(num):

    if num >= 0:
        return num
    else:
        return -num
    
num=int(input("Write a number to covert it to a absolute number:"))

print(f"Absolute num of {num} is",absolute_value(num))