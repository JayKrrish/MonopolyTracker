import math
math

def start():
    print ("Welcome To Jay's Monopoly Tracker")
    print("")

    setSettings()
    homeScreen()

def setSettings():
    global liquidCash
    global Networth
    liquidCash = 1500
    Networth = 1500

def addCash():
    cash = cash + int(input("How much would you like to add: "))

def removeCash():
    cash = cash - int(input("How much would you like to remove: "))

def setCash():
    cash = int(input("How much would you like to add: "))

def addProperty():
    remainingProperty = ["Old Kent Road", "Whitechapel Road", "The Angel, Islington", "Euston Road", "Pentonville Road", "Pall Mall", "Whitehall", "Northumberland Avenue", "Bow Street", "Marlborough Street", "Vine Street", "Strand", "Fleet Street", "Trafalgar Square", "Leicester Square", "Coventry Street", "Piccadilly", "Regent Street", "Oxford Street", "Bond Street", "Park Lane", "Mayfair", "King’s Cross Station", "Marylebone Station", "Fenchurch St Station", "Liverpool St Station", "Electric Company", "Water Works"]

def removeProperty():
    print ("hi")

def homeScreen():
    print("Name: Jay")
    print("")
    print ("Cash:", liquidCash)
    print("")
    print("1. Add Cash")
    print("2. Remove Cash")
    print("3. Set Cash")
    print("4. Add Properties")
    print("5. Remove Properties")
    print("6. Show Properties")
    print("7. Add House / Hotel")
    print

def getChoice():
    print("hi")


def showProperties():
    print ("hi")

start()

#ToDo