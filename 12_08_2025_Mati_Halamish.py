#******************* Q1 ***********************
def q1():
    collatz()

def collatz():
    print ("Enter a number: ", end="")
    # get input 
    num = int(input())
    counter =1
    print (num, "-> ", end="")
    while(num != 1):
        counter += 1
        if (num % 2 == 0):
            num = num // 2
        else:
            num = 3 * num + 1
        print (num , "-> ", end ="")
    print ("Done")
    # print (counter)

#******************* Q2 ***********************
SIZE =12
def q2():
    Q2A()
    Q2B()
    Q2C()

def turn(matrix, i,j ,side):
    """
    Rotate a 2x2 block in the matrix either clockwise or counter-clockwise.
    :param matrix: The matrix containing the block.
    :param i: Row index of the top-left corner of the block.
    :param j: Column index of the top-left corner of the block.
    :param side: "right" for clockwise, "left" for counter-clockwise.
    """
    if side == "right": 
        temp = matrix[i][j]
        matrix[i][j] = matrix[i+1][j]
        matrix[i+1][j] = matrix[i+1][j+1]
        matrix[i+1][j+1] = matrix[i][j+1]
        matrix[i][j+1] = temp
    elif side == "left":
        temp = matrix[i][j]
        matrix[i][j] = matrix[i][j+1]
        matrix[i][j+1] = matrix[i+1][j+1]
        matrix[i+1][j+1] = matrix[i+1][j]
        matrix[i+1][j] = temp


def rotate_pattern(matrix):
    """
    Rotate 2x2 blocks in the matrix based on their position.
    Blocks at even row and column indices are rotated clockwise,
    while blocks at odd row and column indices are rotated counter-clockwise.
    """
    rows = len(matrix)
    cols = len(matrix[0])
    
    for i in range(0, rows, 2):
        for j in range(0, cols, 2):
            # Determine if block is green or red based on position
            # Green if both block_row and block_col are even, or both odd
            block_row = (i // 2)
            block_col = (j // 2)
            if (block_row + block_col) % 2 == 0:
                turn(matrix, i, j, "right")  # clockwise
            else:
                turn(matrix, i, j, "left")   # counter-clockwise


def swap_blocks(matrix, block_size=4, sub_size=2):
    """
    Swap 2x2 submatrices within 4x4 blocks in the matrix.
    Each 4x4 block is divided into four 2x2 submatrices, and the top-left
    and bottom-right submatrices are swapped, as well as the top-right
    and bottom-left submatrices.
    """
    n = len(matrix)
    m = len(matrix[0])
    
    for block_i in range(0, n, block_size):
        for block_j in range(0, m, block_size):

            # Swap top-left with bottom-right sub-block
            for i in range(sub_size):
                for j in range(sub_size):
                    x1 = block_i + i
                    y1 = block_j + j
                    x2 = block_i + (block_size - sub_size) + i
                    y2 = block_j + (block_size - sub_size) + j
                    matrix[x1][y1], matrix[x2][y2] = matrix[x2][y2], matrix[x1][y1]

            # Swap top-right with bottom-left sub-block
            for i in range(sub_size):
                for j in range(sub_size):
                    x1 = block_i + i
                    y1 = block_j + (block_size - sub_size) + j  # top-right sub-block
                    x2 = block_i + (block_size - sub_size) + i
                    y2 = block_j + j                              # bottom-left sub-block
                    matrix[x1][y1], matrix[x2][y2] = matrix[x2][y2], matrix[x1][y1]


# Perform the swap in a 4x4 block with 2x2 submatrices
#swap_blocks(matrix_4x4, block_size=4, sub_size=2)


def print_matrix(matrix):
    for row in matrix:
        print(" ".join(str(x) for x in row))

def initQ2(size = 12):
    matrix = [[None] * size for _ in range(size)]
    counter = 1
    for i in range(size):
        for j in range(size):
            matrix[i][j] = counter
            counter += 1


    rotate_pattern(matrix)
    swap_blocks(matrix)
    return matrix




def Q2A():
    # print_matrix(matrix)
    matrix = initQ2 ()
    sum =0
    for i in range(SIZE):
        sum += matrix[i][8]
    print (sum)

def Q2B():
    matrix = initQ2(SIZE)
    for i in range(SIZE):
        for j in range(SIZE):
            if matrix[i][j] == 89:
                print(f"{i}")
                return

def Q2C(line =7):
    max =0
    matrix = initQ2()

    for i in range(SIZE):
        if matrix[line][i] % 7 == 0:
            if matrix[line][i] > max:
                max = matrix[line][i]
    
    if max == 0: # no number was found
        print ("didnt found a number devideed by 7")
    else:
        print (max)







#********** Q3 ********** 

class Product:
    def __init__(self, name, price):
        self._name = name
        self._price = price

    def get_name(self):
        return self._name

    def set_name(self, name):
        self._name = name
    def get_price(self):
        return self._price
    def set_price(self, price):
        self._price = price



#********** Q4 ********** 
#in order tp get a new data set change the get data function to match the format. 
# i didnt want to do it with input commend so i just inserted the data directly.

money = 80000

paintingsList = []
best_paintings = []
def q4():
    initQ4()
    Q4A()
    Q4B()
    Q4c()
class Painting:
    def __init__(self, name, price, people):
        self._name = name
        self._price = price
        self._people = people

    def get_name(self):
        return self._name

    def set_name(self, name):
        self._name = name

    def get_price(self):
        return self._price

    def set_price(self, price):
        self._price = price

    def get_people(self):
        return self._people


def getPaintingList():
    data = [
        ['Mona Lisa', 5341, 67],
        ['Starry night', 8908, 27],
        ['A girl with a pearl earring', 5914, 13],
        ['This Kiss', 3922, 20],
        ['Las Meninas', 5046, 61],
        ['birth of venus', 5576, 44],
        ['Guernica', 5627, 43],
        ['Arrangement in gray and black', 6680, 46],
        ['the night watch', 4361, 75],
        ['The Last Supper', 4907, 13],
        ['Sunrise impression', 3580, 68],
        ['Freedom leads the people', 5657, 20],
        ['The gypsy woman', 3862, 60],
        ['The sailors\' feast', 5332, 27],
        ['Night hawks', 4420, 44],
        ['The jellyfish raft', 7026, 71],
        ['the swing', 9594, 73],
        ['June flames', 9340, 69],
        ['son of man', 9847, 38],
        ['A storm in the Sea of Galilee', 7555, 56]
    ]

    paintings = []
    for entry in data:
        name, price, people = entry
        paintings.append(Painting(name, price, people))
    return paintings



def bestPaintings(paintingList, moneyLeft, i=0):
    if i == len(paintingList):
        return []

    current = paintingList[i] # we take this pic
    without_current = bestPaintings(paintingList, moneyLeft, i + 1) # we dont take it

    with_current = []
    if current.get_price() <= moneyLeft:
        with_current = [current] + bestPaintings(paintingList, moneyLeft - current.get_price(), i + 1)

    # Compare total people count in both options:

    if sum(p.get_people() for p in with_current) == sum(p.get_people() for p in without_current):
        # If they are equal, prefer the one cost less money
        if sum(p.get_price() for p in with_current) < sum(p.get_price() for p in without_current):
            return with_current
        else:
            return without_current

    # If one option has more people, return that one
    elif sum(p.get_people() for p in with_current) > sum(p.get_people() for p in without_current):
        return with_current
    else:
        return without_current
    
    



def initQ4():
    global paintingsList, best_paintings
    paintingsList = getPaintingList()
    best_paintings = bestPaintings(paintingsList, money)


def Q4A():
    x = (len(best_paintings))
    print (f"number of paintings: {x}")
def Q4B():
    numPeople = sum(p.get_people() for p in paintingsList)  # count people of selected paintings
    print(numPeople)
   

def Q4c():
    totalPrice = 0
    for p in best_paintings:
        totalPrice += p.get_price()
    print(money - totalPrice)



q4()
