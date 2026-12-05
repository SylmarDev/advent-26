# Sylvia 2026
# same but rearrange for maximum distance

order = "roygbv"
orderMap = {c: order.index(c) for c in order}

#for key, value in orderMap.items():
    #print(f"{key}: {value}")

# start is the start, dest is the destination char. both chars
# returns dist of this step
def getDist(start, dest):
    if start not in order or dest not in order:
        print(start, dest)
        raise Exception("invalid input!")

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

def getOccurancesInStr(c, s):
    n = 0
    for l in s:
        if l == c:
            n += 1
    return n

# take an index and return the string ordered by furthest away
def createFarthestAwayString(idx):
    s = ""
    for i in range(len(order)):
        if idx < 0:
            idx = len(order)-1
        s = s + order[idx]
        idx -= 1
    return s

# list of values to check, return value in the list that's furthest from cLoc
def getLongestDist(cLoc, li):
    if len(li) == 1:
        return li[0]

    # return first occurance of anything in li
    # this starts with the furthest away item
    for color in createFarthestAwayString(orderMap[cLoc]):
        if color in li:
            return color

    raise Exception("li had no values...")

# take a string and return it rearranged to make for the longest travel() value
def getLongestRoute(s):
    validDests = {d: getOccurancesInStr(d, s) for d in s}
    cIdx = 'r'
    newRoute = ""
    for i in range(len(s)):
        farthestColor = getLongestDist(cIdx, [key for key, value in validDests.items() if value > 0])
        validDests[farthestColor] -= 1
        newRoute += farthestColor
    return newRoute # farthest route



assert travel("roygbv") == 11
assert travel("vbgyor") == 30
assert travel("vvvvvv") == 35

assert getLongestRoute("vrvbvg") == "rvvvbg"
assert travel("rvvvbg") == 33
assert travel(getLongestRoute("groovyyoyo")) == 55
assert travel(getLongestRoute("roygbvroygbvroygbv")) == 103

with open("input.txt", "r") as file:
    print(travel(getLongestRoute(file.read().strip())))
