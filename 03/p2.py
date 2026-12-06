# Sylvia 2026 Advent of Code

# UNIT TESTS CONSTS
ones = [
"""#...#
.....
.....
.....
#...#
""",
""".#...
....#
.....
#....
...#.
""",
"""..#..
.....
#...#
.....
..#..
""",
"""....#..
.......
#......
.......
......#
.......
..#....
"""
]

sixes = [
"""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""",
"""..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""
]

five = """#.###
.##.#
##.##
.#.#.
.##.#
"""

oneHundredNintySix = """#######
#######
#######
#######
#######
#######
#######
"""

def getLargest(li):
    if len(li) == 0:
        return 0
    x = li[0]
    for i in range(len(li)):
        if x < li[i]:
            x = li[i]
    return x

def getSmallest(li):
    if len(li) == 0:
        return 0
    x = li[0]
    for i in range(len(li)):
        if x > li[i]:
            x = li[i]
    return x

# return a [0-d][0-w]
def getAllSearches(w, d):
    [[x, y] for x, y in range()]
    return 


class Cell:
    val = False # bool for tree there
    x = 0
    y = 0

    def __init__(self, v, _x, _y):
        self.val = v
        self.x = _x
        self.y = _y

    
# THIS IS STILL SQUAREBOUND FOR NOW LOL
class Map:
    bitmap = 0 # overwritten by set
    width = 0
    height = 0
    isSquare = False

    def __init__(self, mapStr):
        # set bitmap
        # unit tests include a trailing '' on the end adding 1 to height
        sArr = mapStr.split("\n")[:-1]
        m = []
        i, j = 0, 0
        for line in sArr:
            m.append([])
            for char in line:
                if char != "#" and char != ".":
                    raise Exception("INVALID STRING!")
                m[i].append(Cell(char == "#", i, j))
                j += 1
            i += 1
        self.bitmap = m
        self.width = getLargest([len(row) for row in m])
        self.height = len(m)
        isSquare = self.width == self.height

    # return tuple of x and y we go out to check from this cell
    def cellValidDistances(self, x, y):
        # if variable distances/square not accepted patch this AND intake
        leftWalk = y
        rightWalk = self.width - y
        downWalk = self.height - x
        return leftWalk, rightWalk, downWalk # these return one more than you should iterate over so just keep to a < and we're fine

    # take a map object and return the int square count for it
    # P2 CHANGE TO ALLOW FOR ROTATED
    def getSquares(self):
        squareCount = 0
        for i in range(len(self.bitmap)):
            for j in range(len(self.bitmap[i])):
                cell = self.bitmap[i][j]
                if cell.val:
                    # check all available distances
                    leftRoom, rightRoom, downRoom = self.cellValidDistances(i, j)
                    print(f"COORDS::[{i}, {j}] [LEFT: {leftRoom}, RIGHT {rightRoom}], DOWN {downRoom}")
                    # GENERATE ENUMBERABLE OF ALL WALKABLE SQUARES
                    for squareSize in getEnumerable(leftRoom, rightRoom, downRoom):
                        isSquare = self.bitmap[i+squareSize][j].val and \
                        self.bitmap[i][j+squareSize].val and \
                        self.bitmap[i+squareSize][j+squareSize].val
                        if isSquare:
                            squareCount += 1

                    
                    # DEBUG PRINT
                    #print(f"CELL: [{i}, {j}][{cell.x}, {cell.y}] VECTOR OUT: [{xOut}, {yOut}]")
        return squareCount

    # print debug info
    def print(self):
        for row in self.bitmap:
            print(["#" if c.val == True else "." for c in row])
        print(f"WIDTH: {self.width}")
        print(f"HEIGHT: {self.height}")

def createMap(s):
    return Map(s)


#DEBUG 
    #m = createMap(s)
    #print(m.print())
    #print(m.getSquares())
    #assert(createMap(s).getSquares() == 1)


for s in ones:
    assert(createMap(s).getSquares() == 1)
    
for s in sixes:
    assert(createMap(s).getSquares() == 6)

assert(createMap(five).getSquares() == 5)
assert(createMap(oneHundredNintySix).getSquares() == 196)

with open("input.txt", "r") as file:
    m = createMap(file.read())
    m.print()
    print(m.getSquares())