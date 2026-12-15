word = "Programming"
seen=[]

for i in word:
    if i not in seen:
        seen.append(i)

        count = 0

        for j in word:
            if i == j:
                count = count + 1

        print(i, "=", count)