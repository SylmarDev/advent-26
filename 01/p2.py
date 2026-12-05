# Sylvia 2026
# Same but reversed, least common ids
#
def multByItself(li):
    if len(li) <= 1:
        return li[0]
    x = 0
    for i in range(len(li)):
        print(i)
        if i == 0:
            x = li[i]
        else:
            x = x * li[i]
    return x


hashmap = {}
with open("input.txt", "r") as file:
    for line in file:
        n = int(line.strip())
        if n in hashmap:
            hashmap[n] += 1
        else:
            hashmap[n] = 1

    shm = sorted([k for k, val in hashmap.items()], key=lambda k: hashmap[k])[:3]
    print(multByItself(shm))

    for key in shm:
        print(f"{key}:{hashmap[key]}")

# proved what we needed it to
"""
    for key in sorted([k for k, val in hashmap.items()], key=lambda k: hashmap[k], reverse=True):
        print(f"{key}:{hashmap[key]}")
"""

# 497, 788, 772
# 302342992
# now we have list
# get 3 most common appearances in the list
