# first N natural numbers through recursion.
def printNatural(n):
    if n>0:
        printNatural(n-1)
        print(n,end=" ")

printNatural(6)
print()
# first N natural numbers through recursion in reverse order.
def printNaturalRev(n):
    if n>0:
        print(n,end=" ")
        printNaturalRev(n-1)
printNaturalRev(6)
print()
# recursive function for frist N odd natural numbers.

def printOdd(n):
    if n>0:
        printOdd(n-1)
        print(2*n-1,end=" ")

printOdd(6)
print()
# recursive function for frist N even natural numbers.

def printEven(n):
    if n>0:
        printEven(n-1)
        print(2*n,end=" ")

printEven(6)
print()
# recursive function for first N odd natural numbers in reverse order.

def printOdd(n):
    if n>0:
        print(2*n-1,end=" ")
        printOdd(n-1)

printOdd(6)
print()
# recursive function for frist N even natural numbers in reverse order.

def printEven(n):
    if n>0:
        print(2*n,end=" ")
        printEven(n-1)

printEven(6)
