# Write a python code to remove the duplicates from a list:
# input : [1,2,2,3,3,4]
# output : [1,4]
lists = [1,2,2,3,3,4]
freq = []
for i in lists:
    if lists.count(i) == 1:
        freq.append(i)
print(freq)


