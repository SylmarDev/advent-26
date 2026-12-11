# Sylvia Rothove 2026 Advent of Code

test = [
    "rgbrgbrgbr",
    "?rv",
    "o??v???y",
    "??bg?v??",
    "??b?????",
    "???"
]

"""
def getNotQMarksAndDists(s):
    d = {} # list of tuples (char, space to subsquent char)
    i = 1
    for c in s:
        if c == "?":
            i += 1
            continue
        if c in [k for k, v in d]:
            d[c] += 1
        d.append((c, i))
        i += 1
    return d
"""

# take substring plus l
def getFullStr(ss, l):
    fs = []
    for i in range(l):
        fs.append(ss[i % len(ss)])
    return "".join(fs)

# n = number of array entries
# v = value they sum to
# written to force 1 as an option
def getNumberPermutations(n, v):
    #arr = [1] * n
    #for li in getNumberPermutationsRecursive(n, v, sum(arr), n, arr):
        #print(li)
    if n == 0:
        for i in range(v):
            print(li[i])
        return 0
    
    if (v == 0 or i <= li[v-1]):
        li[m] = i
        getNumberPermutations(n-1, v+1)

def getNumberPermutationsRecursive(n, v, sumSoFar, topLevel, arr):
    if n == 1 and 0 not in arr:
        print(arr)
    elif n > 0:
        start = 1
        if (n != topLevel):
            start = arr[(-1*n)-1] # the value before this element
        
        for i in range(start, v+1):
            arr[(-1*n)] = i # put i in the nth last index of arr
            getNumberPermutationsRecursive(n-1, v, sumSoFar + i, topLevel, arr)


# [1, 1, 1] => (3, 3)
# [1, 1, 2] => (3, 4)
# [1, 2, 2], [1, 1, 3] => (3, 5)
# [1, 1, 4], [1, 2, 3], [2, 2, 2] => (3, 6)
# l => length of arr to accept, n => value to sum to
def getAllLetterCounts(l, n):
    return [p for p in partitions(n) if len(p) == l]

# shoutouts Nolen
def partitions(n, I=1):
    yield (n,)
    for i in range(I, n//2 +1):
        for p in partitions(n-i, i):
            yield (i,) + p

def permuate(arr):
    if len(arr) == 0:
        return []
    if len(arr) == 1:
        return [arr]
    res = []
    for i in range(len(arr)):
        elem = arr[i]
        rem = arr[:i] + arr[i+1:]
        for p in permuate(rem):
            res.append([elem] + p)
    return res

# i string length, notQMarksWithDistance is a list of (char, spaces before next known character)
"""
def getPossibleStringCombosForLength(row, i, notQMarksWithDistance):
    combos = []
    chars = [qmarkSymbol for qMarkSymbol, distance in notQMarksWithDistance]
    for x in range(len(chars)*len(i)):
        c = ""
        for 
        combos[len(combos)] = c
"""
# realized this was takign the same info as getMinimumCountForRow, superflous?

def getAllVariations(charas, allLcs):
    assert len(allLcs[0]) == len(charas)
    li = []
    for arrangement in allLcs:
        s = ""
        for i in range(len(arrangement)):
            for j in range(arrangement[i]):
                s += charas[i]
        li.append(s)
    return li

# r has ?
def checkEquality(s, r):
    if len(s) != len(r):
        return False
    for i in range(len(s)):
        if r[i] == "?":
            continue
        if r[i] != s[i]:
            return False
    return True

def getMinimumCountForRow(row):
    qMarkCount = row.count("?")
    #notQMarksWithDistance = getNotQMarksAndDists(row) # list of (not qmarks + dist)
    seen = set()
    notQMarks = [c for c in row if c != "?" and c not in seen and not seen.add(c)]
    # I'm brute forcing it for now but I will look up the faster way to
    # figure this out. Right now this will work
    # there's something I can do with the gaps certainly to speed up this search
    # i = length of string we're checking
    if len(notQMarks) == 0:
        return 1
    for i in range(len(notQMarks), len(row)):
        #print(f"--- LEN {i} ---")
        # get all variations of notQMark chars in this len with min of 1 each
        allVariations = getAllVariations(notQMarks, getAllLetterCounts(len(notQMarks), i))
        #print(allVariations)
        # all ... (1, 2, 3), (1, 3, 2), (2, 1, 3)
        allPerms = []
        for vari in allVariations:
            allPerms.append(["".join(s) for s in permuate(list(vari))])
        allPerms = [x for y in allPerms for x in y] # list the lists, it just works
        #print(allPerms)
        for perm in allPerms:
            if checkEquality(getFullStr(perm, len(row)), row):
                print(f"FOUND: {perm} SOLVES {row}")
                return i
    return 1
    

def getSumOfMinimums(rows):
    c = 0
    for row in rows:
        c += getMinimumCountForRow(row)
    return c
    
"""
# [1, 1, 1] => (3, 3)
# [1, 1, 2] => (3, 4)
# [1, 2, 2], [1, 1, 3] => (3, 5)
# [1, 1, 4], [1, 2, 3], [2, 2, 2] => (3, 6)
# l => length of arr to accept, n => value to sum to
for t in [(3, 3), (3, 4), (3, 5), (3, 6)]:
    print(getAllLetterCounts(*t))
    # now we're cooking with gas
    """

assert getMinimumCountForRow(test[0]) == 3
assert getMinimumCountForRow(test[1]) == 2
assert getMinimumCountForRow(test[2]) == 5
assert getMinimumCountForRow(test[3]) == 4
assert getMinimumCountForRow(test[4]) == 1
assert getMinimumCountForRow(test[5]) == 1
assert getSumOfMinimums(test) == 16


with open("input.txt", "r") as file:
    #for li in :
        #print(li)
    s = getSumOfMinimums(file.read().split("\n"))
    print(f"SUM FOUND :: {s}")

print("DONE 04")