# Sylvia 2026

order = "roygbv"
orderMap = {c: order.index(c) for c in order}

#for key, value in orderMap.items():
    #print(f"{key}: {value}")

# start is the start, dest is the destination char. both chars
# returns dist of this step
# TODO: refactor with slicing like getLongestDist in p2
def getDist(start, dest):
    if start not in order or dest not in order:
        print(start, dest)
        raise Exception("invalid input!")

    # we start LOOKING one ahead, otherwise we get 0
    # when we're on the right letter instead of looping around correctly
    idx = orderMap[start]
    target = orderMap[dest]
    n = 0

    while n <= len(order):
        if idx == len(order):
            idx = 0
        # n != 0 checks against r and r returning true on first pass, this makes it loop through again
        if order[idx] == order[target] and n != 0:
            return n
        idx += 1
        n += 1
    raise Exception("it's over")


# take a string of the travel plan, return a sum int of distance travelled
def travel(s):
    if " " in s:
        raise Exception("bro no spaces pls")
    n = 0
    cLoc = 'r'
    for c in s:
        n += getDist(cLoc, c)
        cLoc = c
    # print(f"FINAL TRAVEL RETURN: {n}") # DEBUG
    return n


assert travel("roygbv") == 11
assert travel("vbgyor") == 30
assert travel("vvvvvv") == 35

with open("input.txt", "r") as file:
    print(travel(file.read().strip()))
