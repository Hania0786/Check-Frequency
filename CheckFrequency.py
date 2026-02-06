test_dict = {'Codingal': 2, 'is': 2, 'good': 2, 'for': 2, 'learning': 1} 
print("The original dictionary: ", str(test_dict))
k = 2
res = 0
for key in test_dict:
    if test_dict[key] == k:
        res += 1
print("The number of keys with the value " + str(k) + " is: " + str(res))