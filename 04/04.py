# Sylvia Rothove 2026 Advent of Code

test = [
    "rgbrgbrgbr",
    "?rv",
    "o??v???y",
    "??bg?v??",
    "??b?????",
    "???"
]

# its 10 I'm sleepy we're brute forcing first lol

def getNotQMarksAndDists(s):
    arr = [] # list of tuples (char, space to subsquent char)
    i = 1
    for c in s:
        if c == "?":
            i = 1
            continue
        arr[len(arr)] = (c, i)
        i += 1
    return arr

# take substring plus l
def getFullStr(ss, l):
    i = 0
    fs = ""
    while i < l:
        fs[i] = ss[i % len(ss)]
        i += 1
    return fs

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


def getMinimumCountForRow(row)
    qMarkCount = row.count("?")
    notQMarksWithDistance = getNotQMarksAndDists(row) # list of (not qmarks + dist)
    notQMarks = [qmarkSymbol for qMarkSymbol, distance in notQMarksWithDistance]
    # I'm brute forcing it for now but I will look up the faster way to
    # figure this out. Right now this will work
    # there's something I can do with the gaps certainly to speed up this search
    # i = length of string we're checking
    for i in range(len(notQMarks), len(row)):
        for j in range(i*notQMarks):
            for k in range(i):
                s = ""
                # list of offsets, len = i, and all values in list between 0-len(notQMarks)
                offsets = [x for x in range(i)]
                s[k] = notQMarks[j % len(notQMarks)]

        if (getFullStr(s) == row):
            return i

    return 1
    

def getSumOfMinimums(rows):
    c = 0
    for row in rows:
        c += getMinimumCountForRow(row)
    return c

assert getMinimumCountForRow(test[0]) == 3
assert getMinimumCountForRow(test[1]) == 2
assert getMinimumCountForRow(test[2]) == 5
assert getMinimumCountForRow(test[3]) == 4
assert getMinimumCountForRow(test[4]) == 1
assert getMinimumCountForRow(test[5]) == 1
assert getSumOfMinimums(test) == 16

print("DONE 04")