import sys

try:
    n = int(sys.argv[1])
    print(n > 1 and all(n % i for i in range(2, int(n**0.5) + 1)))
    # Output: True if prime, False otherwise
except (IndexError, ValueError):
    print("Provide an integer")
# qustion2
a = [1, 2]
b = [1, 2]
c = a

print(a == b)  # True: They have the exact same values
print(a is b)  # False: They point to different memory addresses
print(a is c)  # True: They reference the exact same object in memory

# qustion3
def process_list(L):
    for x in L:
        try:
            if x == 0: break
            if x > 0: print(x)
        except TypeError: pass
        
        # qustion 4 
        squares = [x**2 for x in range(1, 21) if x % 10 == 0]
        
        # qustion5
def large_small(a):
    large = small = a[0]

    for i in a:
        if i > large:
            large = i
        if i < small:
            small = i

    return large, small
x = [4, 2, 9, 1, 7]

l, s = large_small(x)

print("Largest =", l)
print("Smallest =", s)