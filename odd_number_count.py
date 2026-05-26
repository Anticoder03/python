l = [4,4,3,2,3,1,3,2,1,1]

count = {}
for i in l:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1

print(count)
count = dict(sorted(count.items(), key=lambda item: item[1], reverse=True))

for k, v in count.items():
    if v % 2 != 0:
        print(k)
        