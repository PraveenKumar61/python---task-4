# 1. Print numbers 1 to 10
for i in range(1, 11):
    print(i)


# 2. Countdown using while loop
count = 5
while count > 0:
    print(count)
    count -= 1
print("Done")


# 3. break and continue
for i in range(1, 6):
    if i == 3:
        continue   # skip 3
    if i == 5:
        break      # stop loop
    print(i)


# 4. String iteration
word = "Python"
for ch in word:
    print(ch)


# 5. Multiplication table of 2
for i in range(1, 6):
    print("2 x", i, "=", 2 * i)


# 6. range with step
for i in range(2, 11, 2):
    print(i)


# 7. Loop with condition
for i in range(1, 6):
    if i % 2 == 0:
        print(i, "Even")
    else:
        print(i, "Odd")
