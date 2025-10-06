

from xml.sax.handler import all_properties


def start():
    print ("Welcome To Jay's Monopoly Tracker")
    print("")

    homeScreen(1500, 1500, [])

def addCash(liquidCash, Networth, ownedProperties):
    toAdd = int(input("How much would you like to add: $"))
    liquidCash = liquidCash + toAdd
    homeScreen(liquidCash, Networth, ownedProperties)

def removeCash(liquidCash, Networth, ownedProperties):
    toRemove = int(input("How much would you like to remove: $"))
    liquidCash = liquidCash - toRemove
    homeScreen(liquidCash, Networth, ownedProperties)

def setCash(liquidCash, Networth, ownedProperties):
    liquidCash = int(input("How much would you like to set cash too: $"))
    homeScreen(liquidCash, Networth, ownedProperties)

def addProperty(liquidCash, Networth, ownedProperties):
    all_properties = getStreets()
    available_to_buy = [p for p in all_properties if p not in ownedProperties]

    print("")
    print("Properties Available To Buy:")
    print("") 
     
    for i, property in enumerate(available_to_buy):
        print(i + 1, property["name"], " - Cost: $", property['cost'])

    print("")
    choice = int(input("Enter the number of the property you want to buy (or 0 to cancel): "))

def removeProperty(liquidCash, Networth, ownedProperties):
    homeScreen(liquidCash, Networth, ownedProperties)

def homeScreen(liquidCash, Networth, ownedProperties):
    print("Name: Jay")
    print("")
    print ("Cash: $", liquidCash)
    print ("Networth: $", Networth)
    print("")
    print("1. Add Cash")
    print("2. Remove Cash")
    print("3. Set Cash")
    print("4. Add Properties")
    print("5. Remove Properties")
    print("6. Show Properties")
    print("7. Add House / Hotel")
    print("8. Remove House / Hotel")
    print("9. Exit")
    print("")
    getChoice(liquidCash, Networth, ownedProperties) 

def getChoice(liquidCash, Networth, ownedProperties):
    choice = int(input("What would you like to do: "))
    if choice == 1:
        addCash(liquidCash, Networth, ownedProperties)
    elif choice == 2:
        removeCash(liquidCash, Networth, ownedProperties)
    elif choice == 3:
        setCash(liquidCash, Networth, ownedProperties)
    elif choice == 4:
        addProperty(liquidCash, Networth, ownedProperties)
    elif choice == 5:
        removeProperty(liquidCash, Networth, ownedProperties)
    elif choice == 6:
        showProperties(liquidCash, Networth, ownedProperties)
    elif choice == 7:
        addHouseHotel(liquidCash, Networth, ownedProperties)
    elif choice == 8:
        removeHouseHotel(liquidCash, Networth, ownedProperties)
    elif choice == 9:
        exit()
    else:
        print("Invalid Choice")
        getChoice()

def showProperties(liquidCash, Networth, ownedProperties):
    homeScreen(liquidCash, Networth, ownedProperties)

def addHouseHotel(liquidCash, Networth, ownedProperties):
    homeScreen(liquidCash, Networth, ownedProperties)

def removeHouseHotel(liquidCash, Networth, ownedProperties):
    homeScreen(liquidCash, Networth, ownedProperties)

def getStreets():
    properties = [
    {"id": 1, "name": "Old Kent Road", "cost": 60, "mortgage": 30, "unmortgage": 33,
     "rent": {"base": 2, "1_house": 10, "2_houses": 30, "3_houses": 90, "4_houses": 160, "hotel": 250},
     "house_cost": 50},

    {"id": 2, "name": "Whitechapel Road", "cost": 60, "mortgage": 30, "unmortgage": 33,
     "rent": {"base": 4, "1_house": 20, "2_houses": 60, "3_houses": 180, "4_houses": 320, "hotel": 450},
     "house_cost": 50},

    {"id": 3, "name": "The Angel, Islington", "cost": 100, "mortgage": 50, "unmortgage": 55,
     "rent": {"base": 6, "1_house": 30, "2_houses": 90, "3_houses": 270, "4_houses": 400, "hotel": 550},
     "house_cost": 50},

    {"id": 4, "name": "Euston Road", "cost": 100, "mortgage": 50, "unmortgage": 55,
     "rent": {"base": 6, "1_house": 30, "2_houses": 90, "3_houses": 270, "4_houses": 400, "hotel": 550},
     "house_cost": 50},

    {"id": 5, "name": "Pentonville Road", "cost": 120, "mortgage": 60, "unmortgage": 66,
     "rent": {"base": 8, "1_house": 40, "2_houses": 100, "3_houses": 300, "4_houses": 450, "hotel": 600},
     "house_cost": 50},

    {"id": 6, "name": "Pall Mall", "cost": 140, "mortgage": 70, "unmortgage": 77,
     "rent": {"base": 10, "1_house": 50, "2_houses": 150, "3_houses": 450, "4_houses": 625, "hotel": 750},
     "house_cost": 100},

    {"id": 7, "name": "Whitehall", "cost": 140, "mortgage": 70, "unmortgage": 77,
     "rent": {"base": 10, "1_house": 50, "2_houses": 150, "3_houses": 450, "4_houses": 625, "hotel": 750},
     "house_cost": 100},

    {"id": 8, "name": "Northumberland Avenue", "cost": 160, "mortgage": 80, "unmortgage": 88,
     "rent": {"base": 12, "1_house": 60, "2_houses": 180, "3_houses": 500, "4_houses": 700, "hotel": 900},
     "house_cost": 100},

    {"id": 9, "name": "Bow Street", "cost": 180, "mortgage": 90, "unmortgage": 99,
     "rent": {"base": 14, "1_house": 70, "2_houses": 200, "3_houses": 550, "4_houses": 750, "hotel": 950},
     "house_cost": 100},

    {"id": 10, "name": "Marlborough Street", "cost": 180, "mortgage": 90, "unmortgage": 99,
     "rent": {"base": 14, "1_house": 70, "2_houses": 200, "3_houses": 550, "4_houses": 750, "hotel": 950},
     "house_cost": 100},

    {"id": 11, "name": "Vine Street", "cost": 200, "mortgage": 100, "unmortgage": 110,
     "rent": {"base": 16, "1_house": 80, "2_houses": 220, "3_houses": 600, "4_houses": 800, "hotel": 1000},
     "house_cost": 100},

    {"id": 12, "name": "The Strand", "cost": 220, "mortgage": 110, "unmortgage": 121,
     "rent": {"base": 18, "1_house": 90, "2_houses": 250, "3_houses": 700, "4_houses": 875, "hotel": 1050},
     "house_cost": 150},

    {"id": 13, "name": "Fleet Street", "cost": 220, "mortgage": 110, "unmortgage": 121,
     "rent": {"base": 18, "1_house": 90, "2_houses": 250, "3_houses": 700, "4_houses": 875, "hotel": 1050},
     "house_cost": 150},

    {"id": 14, "name": "Trafalgar Square", "cost": 240, "mortgage": 120, "unmortgage": 132,
     "rent": {"base": 20, "1_house": 100, "2_houses": 300, "3_houses": 750, "4_houses": 925, "hotel": 1100},
     "house_cost": 150},

    {"id": 15, "name": "Leicester Square", "cost": 260, "mortgage": 130, "unmortgage": 143,
     "rent": {"base": 22, "1_house": 110, "2_houses": 330, "3_houses": 800, "4_houses": 975, "hotel": 1150},
     "house_cost": 150},

    {"id": 16, "name": "Coventry Street", "cost": 260, "mortgage": 130, "unmortgage": 143,
     "rent": {"base": 22, "1_house": 110, "2_houses": 330, "3_houses": 800, "4_houses": 975, "hotel": 1150},
     "house_cost": 150},

    {"id": 17, "name": "Piccadilly", "cost": 280, "mortgage": 140, "unmortgage": 154,
     "rent": {"base": 24, "1_house": 120, "2_houses": 360, "3_houses": 850, "4_houses": 1025, "hotel": 1200},
     "house_cost": 150},

    {"id": 18, "name": "Regent Street", "cost": 300, "mortgage": 150, "unmortgage": 165,
     "rent": {"base": 26, "1_house": 130, "2_houses": 390, "3_houses": 900, "4_houses": 1100, "hotel": 1275},
     "house_cost": 200},

    {"id": 19, "name": "Oxford Street", "cost": 300, "mortgage": 150, "unmortgage": 165,
     "rent": {"base": 26, "1_house": 130, "2_houses": 390, "3_houses": 900, "4_houses": 1100, "hotel": 1275},
     "house_cost": 200},

    {"id": 20, "name": "Bond Street", "cost": 320, "mortgage": 160, "unmortgage": 176,
     "rent": {"base": 28, "1_house": 150, "2_houses": 450, "3_houses": 1000, "4_houses": 1200, "hotel": 1400},
     "house_cost": 200},

    {"id": 21, "name": "Park Lane", "cost": 350, "mortgage": 175, "unmortgage": 193,
     "rent": {"base": 35, "1_house": 175, "2_houses": 500, "3_houses": 1100, "4_houses": 1300, "hotel": 1500},
     "house_cost": 200},

    {"id": 22, "name": "Mayfair", "cost": 400, "mortgage": 200, "unmortgage": 220,
     "rent": {"base": 50, "1_house": 200, "2_houses": 600, "3_houses": 1400, "4_houses": 1700, "hotel": 2000},
     "house_cost": 200}
    ]
    return properties

def getStations():
    stations = [
    {"id": 23, "name": "King’s Cross Station", "cost": 200, "mortgage": 100, "unmortgage": 110,
     "rent": {"1_owned": 25, "2_owned": 50, "3_owned": 100, "4_owned": 200}},

    {"id": 24, "name": "Marylebone Station", "cost": 200, "mortgage": 100, "unmortgage": 110,
     "rent": {"1_owned": 25, "2_owned": 50, "3_owned": 100, "4_owned": 200}},

    {"id": 25, "name": "Fenchurch St Station", "cost": 200, "mortgage": 100, "unmortgage": 110,
     "rent": {"1_owned": 25, "2_owned": 50, "3_owned": 100, "4_owned": 200}},

    {"id": 26, "name": "Liverpool St Station", "cost": 200, "mortgage": 100, "unmortgage": 110,
     "rent": {"1_owned": 25, "2_owned": 50, "3_owned": 100, "4_owned": 200}}
]
    return stations

def getUtilities():
    utilities = [
    {"id": 27, "name": "Electric Company", "cost": 150, "mortgage": 75, "unmortgage": 83,
     "rent": {"1_owned": "4 × dice roll", "2_owned": "10 × dice roll"}},

    {"id": 28, "name": "Water Works", "cost": 150, "mortgage": 75, "unmortgage": 83,
     "rent": {"1_owned": "4 × dice roll", "2_owned": "10 × dice roll"}}
]
    return utilities

start()

#ToDo

#Store data of each property in dictionary

#Set way to store properties
#Set way to store houses / hotels
#Set way to calculate networth
#Make it look pretty