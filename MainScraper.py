#IMPORTS
import requests
from bs4 import BeautifulSoup
import random

import warnings #Hiding deprecation warnings

#EXTRA ERROR HANDLING
#Use this code to hide deprecation warnings for the findChildren function
warnings.filterwarnings("ignore", category=DeprecationWarning)

#VARIABLE DEFINITIONS
mountList = []
count = 0

#MAIN PROGRAM

#Set up an agent to scrape data from the site
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36"}

#Set the url and ping the website
url = "https://www.worlddata.info/highest-mountains.php"
response = requests.get(url, headers = headers)

#Use the data from pinging the website to make html text with beautifulsoup
soup = BeautifulSoup(response.text, "html.parser")


#CHECK THROUGH THE LIST

#Look for class table on page
tables = soup.findChildren("table")
#Set the first table to the variable mountain_table
mountain_table = tables[0]
#Find each row, which is defined with th and tr
rows = mountain_table.findChildren(["th","tr"])

#For each row, check the cells, defined by td, and append the mountain data to a list
for row in rows:
    cells = row.findChildren(["td"])
    for cell in cells:
        mountain = cell.string
        mountList.append(mountain)

#Use a list comprehension to split up the data of each item in the list into the 4 different pieces of info on a mountain
split_mounts = [mountList[i: i + 4] for i in range(0, len(mountList), 4)]

#Print a title
print("|--TOP 14 TALLEST MOUNTAINS---|" + "\n")

print("Commands:\n1 = Random Mountain,\n2 = Specific Mountain,\n3 = All Mountains,\n4 = Exit Program\n\n")

user_inpt = int(input("Enter a command to run:"))
while user_inpt != 4:
    if user_inpt == 3:
        # For every item in the list print the value, but after 4 items, place a new line in between
        for item in split_mounts:
            for value in item:
                count += 1
                if count < 5:
                    print(value)
                else:
                    print(value + "\n")
                    count = 0
        #break

    if user_inpt == 1:
        key = random.randint(0, len(split_mounts)-1)
        mountainOutput = split_mounts[key]
        print(split_mounts[key])
        #break

    if user_inpt == 2:
        v = int(input("Enter which mountain to choose (1-14): "))
        v = v - 1
        print(split_mounts[v])
        #break

    user_inpt = int(input("Enter a command to run:"))


print("Goodbye!")