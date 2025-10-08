import rich
import requests
import art
import random
from rich import print
from art import *
import os, time

# API setup
token = "42ba4e95adddc8a46b20b8a5a6001ac015dd48c8" # my API key
url = "https://api.waqi.info/search/" # URL to World Air Quality Index API

os.system('cls') # Clear terminal content

# ============================================
# INTRODUCTION & TITLE SEQUENCE
# ============================================
print("[cyan]Hello, my name is[/cyan]")
Art=text2art("C A S S A N D R A","xsansi") 

print("[bold bright_magenta]"+ Art + "[/bold bright_magenta]")
print("[dim]Which stands for:[/dim]\n")
print("[cyan]Climate Articulation System: Sonnets And Notes Derived from Regional Air[/cyan]\n")

# ============================================
# USER INPUT: GET CITY FROM USER
# ============================================
cityChoice = ""
print("[bold yellow]I'd love to write you a poem![/bold yellow]")

looper = True
while looper:
    print("\n[yellow]What city do you live in?[/yellow]\n")

    cityChoice = input()
    citychoice = cityChoice.lower()

    # Make API request with user's city as keyword
    response = requests.get(url, params={"token": token, "keyword": cityChoice})
    results = response.json() # Convert response to JSON format

    # Check if API call was successful
    if response.status_code != 200:
        print(f"[bold red]Error: Unable to connect to the API. Status code: {response.status_code}[/bold red]")
        exit()

    responseData = results['data']

    # Error handling: if no data found for the city, prompt user to try again
    errorMessageList = [
        "Sorry, looks like I cant find any info on that city, so I can't write a poem for you, try again using only the city name", 
        "Hmm, I looked high and low for information about that city but I found nothing, try again and make sure the spelling is correct", 
        "Look friend, I've never heard of that city, are you sure you entered it correctly? Try again with another city and I'll write you a poem about it!", 
        "Ummmm... I've never heard of that place, try again with a different city and then I can start writing"
    ]
    if not responseData or len(responseData) == 0:
        print(f"\n[bold red]" + random.choice(errorMessageList) + "[/bold red]")
    elif responseData or len(responseData) != 0:
        looper = False  # Exit loop when valid city data is found

citychoice = cityChoice.lower()

# ============================================
# COLLECT STATION NAMES FOR POEM MATERIAL
# ============================================
# Success messages to display after finding valid city
successMessageList = [
    f"Oh wow, I've always wanted to visit {cityChoice}, unfortunately I am confined to these pixels and networks hahaha :')",
    f"Oh scoot! How lucky you are to reside in {cityChoice} it's such a lovely city",
    f"What a wonderful city! And, they have such fast networks there too, I've always loved sending my packets through {cityChoice}",
    f"Ahh...{cityChoice}, the city of angels. Or...wait...I think I'm confused... Lets call it the city of intrigue....hahahahaha",
    f"Ahh yes, {cityChoice}, the place where it sometimes rains, and sometimes shines! The city where there are people and lights!"
]

stationList = []

# Extract monitoring station names from API response
# Skip the first station (usually matches the city name) and collect the rest for more specificity
for item in responseData:
    fullStationName = str(item['station']['name'])
    stationNameSplit = fullStationName.split(",")
    if stationNameSplit[0].lower() != cityChoice:
        stationList.append(stationNameSplit[0])

# ============================================
# CHARACTERISTICS LIST FOR USER CHOICE
# ============================================
# List of characteristics about the city - some reference specific stations, some are generic
characteristicList = [
    f"The smell of hay near {random.choice(stationList)}",
    "The apples",
    "Winter",
    f"The small rodent kingdom of {random.choice(stationList)}",
    "The old bridge",
    "The new bridge",
    f"The footpath near {random.choice(stationList)}",
    "The uncouth mayor",
    f"The undying beauty of {random.choice(stationList)}",
    f"The polite worker with short brown hair at the coffee shop across the street from {random.choice(stationList)} weather station",
    "The smothering, pleasing, fragrant cement",
    f"The dryadic churl of {random.choice(stationList)}",
    "The unfitting transit system",
    "The summer",
    "The fall",
    "The spring",
    "The undone local celebrity",
    "The interminable rain",
    f"The scary cloud above {random.choice(stationList)}",
    "The big tree on the hill",
    f"The {random.choice(stationList)} farmers market",
    f"The whispering wind blowing from {random.choice(stationList)}",
    f"The bus line between {random.choice(stationList)} and {random.choice(stationList)}",
    "The main square",
    "The idea of it when you were 14",
    "The stone hollow",
    "The golden afternoons",
    "The giggles"
]

# ============================================
# LOADING ANIMATION: FAKE COORDINATE SEARCH
# ============================================
os.system('cls')

loadingSymbols = [
    "*-.",
    "   *-.",
    "      *-.",
    "         *-.",
    "            *-.",
    "               *-.",
    "                  *-.",
    "                    *-.",
    "                      *-.",
    "                        *-."
]

# Display random coordinates cycling through before showing real location
for i in range(10):
    Art=text2art(f"Latitude: {random.uniform(-180,180)}","sunday_cuddle")
    print("[dim magenta]"+ Art + "[/dim magenta]")
    Art=text2art(f"Longitude: {random.uniform(-180,180)}","sunday_cuddle")
    print("[dim magenta]"+ Art + "[/dim magenta]")
    print(loadingSymbols[i])
    time.sleep(0.1)
    os.system('cls')

# Display actual coordinates from API data
latitude = responseData[0]['station']['geo'][0]
longitude = responseData[0]['station']['geo'][1]
Art=text2art(f"Latitude: {latitude}","sunday_cuddle")
print("[bright_magenta]"+ Art + "[/bright_magenta]")
Art=text2art(f"Longitude: {longitude}","sunday_cuddle")
print("[bright_magenta]"+ Art + "[/bright_magenta]")

# ============================================
# USER INTERACTION: CHOOSE WHAT THEY LOVE
# ============================================
print(f"[yellow]\n" + random.choice(successMessageList) + "[/yellow]\n")

print(f"[cyan]What do you adore most about it from the list below?[/cyan]\n")

# Generate 3 unique random options from characteristics list
option1 = random.choice(characteristicList)
option2 = random.choice(characteristicList)
option3 = random.choice(characteristicList)

# Ensure all three options are different
while True:
    if option1 == option2 or option1==option3 or option3==option2:
        option1 = random.choice(characteristicList)
        option2 = random.choice(characteristicList)
        option3 = random.choice(characteristicList)
    elif option1 != option2 and option1 != option3 and option2 != option3:
        break

# Display the three options
print(f"1. {option1}")
print(f"2. {option2}")
print(f"3. {option3}\n")

adoringChoice = ""
notTheirChoice = ""

print("[dim]Enter your choice, 1, 2, or 3:[/dim]\n ")

# Get user's choice and validate input
while True:
    adoringChoice = str(input())

    if adoringChoice == "1":
        adoringChoice = option1
        notTheirChoice = option3  # Store an option they didn't pick for later dialogue
        break
    elif adoringChoice == "2":
        adoringChoice = option2
        notTheirChoice = option1
        break
    elif adoringChoice == "3":
        adoringChoice = option3
        notTheirChoice = option2
        break
    else:
        print("\n[red]Sorry chump, thats not one of the options, please enter your choice, 1, 2, or 3...[/red]")

# ============================================
# TRANSITION TO POEM GENERATION
# ============================================
# Various responses acknowledging user's choice
letsStartWritingList = [
    f"I too love {adoringChoice.lower()}, now that I understand your taste a bit better, I think it's time for me to write you a poem",
    f"Hmmm, intresting choice, I personally would have picked {notTheirChoice.lower()}, but who am I to judge your taste, we've only just met after all...\nNow, lets get started on this poem I promised you",
    f"Well yes, {adoringChoice.lower()} is somewhat loveable, let me now weave it into a little sonnet poem for you my new friend",
    f"Wow, my bet was on you picking {notTheirChoice.lower()}... you surprise me friend!\nNow let me cook up some poesie for you!",
    f"To be honest, you seem like the type to adore {notTheirChoice.lower()}, but you know what, I also can kind of see you as a lover of {adoringChoice.lower()}\nNow I will unravel that love of yours, and tie it back up in a poem shaped like a bow!"
]
print("\n")
print(random.choice(letsStartWritingList))
print("\n[dim]Press any key to start my up my practical little thought engine and receive your poem[/dim]")
while True:
    if input():
        break

# ============================================
# "THINKING" ANIMATION
# ============================================
print("\n[cyan]Commencing thought process....[/cyan]")
time.sleep(2)
print(loadingSymbols[0])
time.sleep(1)
print("\n[magenta]Accessing geographically relevant romance...[/magenta]")
time.sleep(2)
print(loadingSymbols[2])
time.sleep(1)
print("\n[magenta]Triangulating heart center...[/magenta]")
time.sleep(2)
print(loadingSymbols[4])
time.sleep(1)

os.system('cls') 

# ============================================
# ASCII ART ANIMATION
# ============================================
filenames = ["frame1.txt","frame2.txt"]

# Function to animate ASCII art frames from text files
# Source for animator code: https://www.youtube.com/watch?v=JavJqJHLo_M&t=315s
def animator(filenames, delay = 10, repeat = 6):
    frames = []
    switch = 1  # Toggle between colors for alternating frames

    # Read all frames from files
    for name in filenames:
        with open(name, "r", encoding = "utf8") as f:
            frames.append(f.readlines())
    
    # Display frames in alternating colors
    for i in range(repeat):
        for frame in frames:
            if switch == 1:
                print("[cyan]" + "".join(frame) + "[/cyan]")
                time.sleep(delay)
                os.system('cls')
                switch = 0
            elif switch == 0:
                print("[magenta]" + "".join(frame) + "[/magenta]")
                time.sleep(delay)
                os.system('cls')
                switch = 1

animator(filenames, delay = 0.5,  repeat = 3)
print("\n")

# ============================================
# WORD BANKS FOR POEM GENERATION
# ============================================
nounList = [
    "child", "apple", "dungeon", "honey", "silver", "hound", "beast", "tree",
    "sapling", "cordial", "breadcrumb", "rake handle", "honour", "prize", "age",
    "bracelet", "oath", "sauce", "hint", "clue", "wink", "zest", "lips", "trap",
    "milk", "flesh", "dogs", "oats", "glass", "armour", "body", "horse", "fish",
    "festival", "blade", "beggar", "merchant", "frost", "debt", "book", "student",
    "speech", "law", "silk", "acorn with god inside of it"
]

adjectiveList = [
    "forgotten", "ancient", "golden", "wild", "bitter", "sweet", "cruel", "gentle",
    "hidden", "lost", "broken", "sacred", "cursed", "blessed", "stolen", "faithful",
    "treacherous", "noble", "wicked", "innocent", "silver", "crimson", "pale", "dark",
    "radiant", "twisted", "eternal", "fleeting", "hollow", "abundant", "scarce",
    "precious", "worthless", "sharp", "dull", "frozen", "burning", "silent",
    "thunderous", "magnificent", "humble", "proud", "shattered", "whole", "forbidden",
    "permitted", "mortal", "divine", "weary", "restless"
]

verbList = [
    "whispering", "guarding", "betraying", "seeking", "hiding", "revealing",
    "remembering", "forgetting", "devouring", "nourishing", "binding", "freeing",
    "haunting", "protecting", "cursing", "blessing", "stealing", "granting",
    "breaking", "mending", "warning", "tempting", "guiding", "misleading",
    "sleeping", "awakening", "weeping", "laughing", "hunting", "fleeing",
    "following", "abandoning", "claiming", "rejecting", "shining", "fading",
    "growing", "withering", "speaking", "silencing", "singing", "screaming",
    "watching", "ignoring", "transforming", "destroying", "saving", "condemning",
    "waiting", "rushing"
]

# ============================================
# DATA MISINTERPRETATION & WARPING
# ============================================
uid = responseData[0]["uid"]  # Get station unique identifier
aqi = responseData[0]["aqi"]  # Get air quality index

# Misinterpret the data by dividing UID by AQI to create a "warped" number
# This serves no practical purpose but incorporates the assignment requirement to misuse data
def warpData(val1,val2):
    val3 = val1/val2
    return round(val3)

warped = warpData(int(uid),int(aqi))

# ============================================
# POEM OUTPUT
# ============================================
# Generate and display poem using random word combinations, 
# the user's adoringChoice, and the warped data number

# Line 1: Two random adjectives + random noun
Art=text2art(f"{random.choice(adjectiveList)} {random.choice(adjectiveList)} {random.choice(nounList)}","subscript2")
print("[bold bright_white]"+ Art + "[/bold bright_white]\n")
time.sleep(2)

# Line 2: User's chosen characteristic
Art=text2art(adoringChoice,"smooth2") 
print("[bold yellow]"+ Art + "[/bold yellow]\n")
time.sleep(2)

# Line 3: Incorporates the warped data (misinterpreted UID/AQI)
Art=text2art(f"forget it {warped} times","thin3") 
print("[bold cyan]"+ Art + "[/bold cyan]\n")
time.sleep(2)

# Line 4: Random adjective
Art=text2art(random.choice(adjectiveList),"whimsy") 
print("[bright_blue]"+ Art + "[/bright_blue]")
time.sleep(2)

# Line 5: Another random adjective
Art=text2art(random.choice(adjectiveList),"sub-zero") 
print("[bright_magenta]"+ Art + "[/bright_magenta]")
time.sleep(2)

# Line 6: Two random nouns
Art=text2art(f"{random.choice(nounList)} {random.choice(nounList)}","subscript2")
print("[green]"+ Art + "[/green]")
time.sleep(2)

# Line 7: Random adjective + verb + noun (complete phrase)
Art=text2art(f"{random.choice(adjectiveList)} {random.choice(verbList)} {random.choice(nounList)}","xsans")
print("[bold magenta]"+ Art + "[/bold magenta]")
time.sleep(2)

# ============================================
# CLOSING
# ============================================
print("\n[dim cyan]~ CASSANDRA has spoken ~[/dim cyan]\n")