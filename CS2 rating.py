from datetime import datetime
import time
import sys
import json
import os
import math
import shutil

os.system("title " + "Xameren's CS2 evaluation script")

# May this serve as a warning to whoever will read and attempt to fix this code
# Amounts of time spent on rewriting, refactoring and debugging:
# 9 WHOLE HOURS in a SINGLE SESSION from 7pm to 4am
# 3 Additional hours

TotalExceptions = 0

Kills = 0
Deaths = 0  
Assists = 0
HS = 0
WR = 0
Damage = 0

TotalTotalRating = 0
TotalKillRating = 0
TotalAssistRating = 0
TotalHSrating = 0
TotalDamageRating = 0

Rounds = 0
Matches = 0
Wins = 0
Draws = 0
Losses = 0

SaveFile = "Savefile.json"
GameList = []
UnsafeSaveFileFlag = False

STARTING_OFFSET_LEFT = 4
STARTING_OFFSET_RIGHT = 0

# Meant for changing the color of print statements
# print(f"This text would be normal {RED} This text would be red {END} This text would go back to being normal")
# Be aware that it does not automatically reset the color for the next line.
# print(f"{RED} This text will be red")
# print("But this would also be red")

GREEN = '\033[92m'
YELLOW = '\033[93m'
RED = '\033[91m'
BOLD = '\033[1m'
END = '\033[0m'


def rating(Newkills, NewDeaths, NewAssists, NewHS, NewDamage, NewRounds, NewWin, AddMatchTotal, MatchDate = "N/A"):
    global TotalRating, Rounds, Kills, Deaths, Assists, HS, Damage, Matches, TotalAssistRating, TotalDamageRating, TotalHSrating,TotalKillRating, GameList, TotalTotalRating, Wins, Draws, Losses
    
    # Calculates your rating

    KillRating = min(min(safediv(Newkills, (NewRounds*1.25)), 1)*0.4
                     +min(safediv(Newkills, NewDeaths)/1.25, 1)*0.4
                     -min(safediv(NewDeaths, NewRounds), 1)*0.2, 1)

    AssistRating= min(min(safediv(NewAssists, (NewRounds*0.5)), 1)*0.6
                      +min(safediv(NewAssists, (NewAssists+Newkills)), 1)*0.4
                      , 1)

    HSrating = min(NewHS/100*0.6
                   +min(NewHS/100*Newkills/Newkills, 1)*0.4
                   , 1)

    DamageRating = min(min(safediv(NewDamage, (NewRounds*125)), 1)*0.5
                       +min(safediv(Newkills, (NewRounds*1.25)), 1)*0.3
                       +min(safediv(NewDamage, Newkills)/125, 1)*0.2, 1)
    
    # In kill rating, your kills per round is worth 40% of the rating, your kills per deaths is worth 40% and your deaths per round is worth 20%
    # In assist rating, your Assits per round is worth 60% and your assists per (Kills+assists) is worth 40%
    # In HS rating, your headshot percentage is worth 60% and your headshot kills are worth 40%
    # In damage rating, your damage per round is worth 50%, your kills per round are worth 30% and your damage per kills are worth 20%
    # As to why some values have a multiplier of 125, 1.25 or 0.5, I can't tell you


    # Sets the current date as the 
    if AddMatchTotal:
        MatchDate = datetime.now().strftime("%d/%m/%Y")
    
    TotalRating = KillRating*0.4+DamageRating*0.3+HSrating*0.2+AssistRating*0.1

    #This will add the statistics to the profile
    if AddMatchTotal:
        # Adds a win, loss, or a draw to the stats
        if NewWin == "y":
            Wins += 1
        elif NewWin == "draw" or NewWin == "d":
            Draws += 1
        elif NewWin == "n":
            Losses += 1

        Kills += Newkills
        Deaths += NewDeaths
        Assists += NewAssists
        HS += NewHS
        Damage += NewDamage
        Rounds += NewRounds
        TotalAssistRating += AssistRating
        TotalDamageRating += DamageRating
        TotalHSrating += HSrating
        TotalKillRating += KillRating
        TotalTotalRating += 0.4*KillRating+0.3*DamageRating+0.2*HSrating+0.1*AssistRating
        
        Matches += 1

        TotalTotalRating = 0.4*TotalKillRating+0.3*TotalDamageRating+0.2*TotalHSrating+0.1*TotalAssistRating

        # 22.12.26 i DESPISE you xameren from 2024 I HATE you. WHAT IS THIS NAMING SCHEME???
        # I am working around this. Atleast for now.
        
        #Adds a match to the list of games in the format of K:, D:, A:, HS:, DMG:, Rounds:, Win:, Date:

        GameList.insert(0, f"K: {Newkills}, D: {NewDeaths}, A: {NewAssists}, HS: {NewHS}, DMG: {NewDamage}, Rounds: {NewRounds}, Win: {NewWin}, Date: {MatchDate}")

    stats = {
        "Kills": Newkills,
        "Deaths": NewDeaths,
        "Assists": NewAssists,
        "HS": NewHS,
        "Damage": NewDamage,
        "Rounds": NewRounds,
        "Win": NewWin,
        "AssistRating": AssistRating,
        "HSrating": HSrating,
        "KillRating": KillRating,
        "DamageRating": DamageRating,
        "TotalRating": TotalRating,
        "MatchDate": MatchDate
        }
    matchstats(stats)


def register():
    global Username, Kills, Deaths, Assists, HS, Damage, Matches, WR

    reset = True
    finished = False

    while reset:
        print("Welcome to xameren's CS2 evaluation tool")
        print("What's your Username?")
        Username = input("Your Username:")

        print("\033[H\033[J", end="")
        print("Do you want to import your stats?")
        print("You will be prompted to fill your KD, kills, assists, deaths, HS% and damage from your last round (y/n)")
        fillornot = input("")

        if fillornot.lower() == "y":
            addmatch()
            reset = False

        # if the user does not want to fill their last round statistics, dont force him
        elif fillornot.lower() == "n":
            print("Alright, no problem")
            reset = False
            time.sleep(1)
            break


def safediv(x, y):
    if y != 0:
        return x/y
    else:
        return 0


# Calculates win rate
def WRcalc():
    if Matches:
        return round((Wins/Matches)*100, 2)
    else:
        return 0


# Determines what color a statistic should be (must provide a number on a scale of 1 to 100) (Low = bad, High = good)
def Coloring(number):
    match number:
        case -100:
            return END
        case x if x < 33:
            return RED
        case x if x  < 66:
            return YELLOW
        case _:
            return GREEN
    

# Determines what color a statistic should be (must provide a number on a scale of 1 to 100) (Low = good, High = bad)
def ColoringLow(number):
    match number:
        case -100:
            return END
        case x if x  < 33:
            return GREEN
        case x if x  < 66:
            return YELLOW
        case _:
            return RED
    

def resulttext(result):
    match result:
        case "y":
            return f"{GREEN}Won{END}"
        case "n":
            return f"{RED}Lost{END}"
        case _:
            return "Drawn"


def header(stats):
    Win = stats['Win']
    Rounds = stats['Rounds']
    MatchDate = stats['MatchDate'] or "N/A"

    print("Match rating")
    print(f" Name: {Username}")
    print(f" Date: {MatchDate}")
    print(f" Match {resulttext(Win)}")
    print(f" Rounds: {Rounds}")


leftsection = ""
rightsection = ""


def section(title = "", stats = {}, position = "left", setup = "", STARTING_OFFSET_LEFT = STARTING_OFFSET_LEFT, STARTING_OFFSET_RIGHT = STARTING_OFFSET_RIGHT):
    #   This function works by setting it up using section(setup = "start"), then adding data into it, and then finally
    #   drawing it using section(setup = "draw").
    #
    #   Optional values have a star before their name
    #
    #  SETUP
    #  -> start -- prepares data collection
    #      *STARTING_OFFSET_LEFT
    #      *STARTING_OFFSET_RIGHT
    #
    #  -> draw  -- draws the final screen
    #
    #  ADDING DATA
    #   Title = ""           -- Title of the section
    #   Stats = (
    #           Name         -- String showing the name of the stat
    #           Rating       -- Value determining which color to show. Uses the Coloring/ColoringLow function. -100 = default
    #           Value        -- Value shown to the user
    #           colorsetting -- Can either be "low" or "high" / Should high or low numbers be considered "good" (green)?
    #   )
    #   *Position -- Can either be "Left" or "Right" / On what side should it render?

    global leftsection, rightsection

    match setup:
        case "start":
            leftsection = "\n" * STARTING_OFFSET_LEFT
            rightsection = "\n" * STARTING_OFFSET_RIGHT
            return

        case "draw":
            print(rightsection)
            print("\033[H", end="")
            print(leftsection)
            return


    offset = ""
    if position == "right":
        offset = " " * 40


    intermediary = ""

    intermediary += f"\n {offset} {title} \n"

    for name, rating, value, colorsetting in stats:
        if colorsetting == "high":
            color = Coloring(rating)
        else:
            color = ColoringLow(rating)

        intermediary += f"{offset} {color} {name} {value} {END} \n"

    match position:
        case "left":
            leftsection += intermediary
        case "right":
            rightsection += intermediary


def matchcontent(stats):

    # Make it more readable
    Kills = stats['Kills']
    Deaths = stats['Deaths']
    Assists = stats['Assists']
    HS = stats['HS']
    Damage = stats['Damage']
    Rounds = stats['Rounds']
    Win = stats['Win']
    AssistRating = stats['AssistRating']
    HSrating = stats['HSrating']
    KillRating = stats['KillRating']
    DamageRating = stats['DamageRating']
    TotalRating = stats['TotalRating']
    MatchDate = stats['MatchDate'] or "N/A"

    # Avoid division tomfoolery
    Damage = Damage or 1
    Rounds = Rounds or 1
    Deaths = Deaths or 1
    Kills = Kills or 1

    section(setup = "start")


    section(
        title = "",
        stats = [
            ("XMRating", TotalRating*100, round(TotalRating*100, 3), "high"),
            (" Kill rating", KillRating*100, round(KillRating*100, 3), "high"),
            (" Damage rating", DamageRating*100, round(DamageRating*100, 3), "high")
        ])

    section(
        title = "Kills",
        stats = [
            (" Total", safediv(Kills, Rounds)*100, Kills, "high"),
            (" Kills/Round", safediv(Kills, Rounds)*100, round(safediv(Kills, Rounds), 3), "high"),
            (" K/D", safediv(Kills, Deaths)/1.2*100, round(safediv(Kills, Deaths), 3), "high")
        ])

    section(
        title = "Deaths",
        stats = [
            (" Total", safediv(Deaths, Rounds)*100, Deaths, "low"),
            (" Deaths/Round", safediv(Deaths, Rounds)*100, round(safediv(Deaths, Rounds), 3), "low")
        ])

    section(
        title = "Assists",
        stats = [
            (" Total", safediv(Assists, Rounds)/1*100, Assists, "high"),
            (" Assists/Round", safediv(Assists, Rounds)/1*100, round(safediv(Assists, Rounds), 3), "high")
        ])

    section(
        title = "",
        stats = [
            (" HS rating", HSrating*100, round(HSrating*100, 3), "high"),
            (" Assist Rating", AssistRating*100, round(AssistRating*100, 3), "high")
        ],
        position = "right")

    section(
        title = "Headshots",
        stats = [
            (" Total", HS/safediv(100, Kills), round(HS/100*Kills, 3), "high"),
            (" Headshots/Round", HS/100*safediv(Kills, Rounds)/1*100, round(HS/100*safediv(Kills, Rounds), 3), "high"),
            (" Headshot%", HS, HS, "high")
        ],
        position = "right")

    section(
        title = "Damage",
        stats = [
            (" Total", Damage/(Rounds*130)*100, Damage, "high"),
            (" Damage/Round", safediv(Damage, (Rounds*130))*100, round(safediv(Damage, Rounds), 3), "high"),
            (" Average/Kill", safediv(Damage, Kills)/125*100, round(safediv(Damage, Kills), 3), "high")
        ],
        position = "right")

    section(setup = "draw")


def footer():
    input("\nPress enter to exit")


def matchstats(stats):
    print("\033[H\033[J", end="")
    header(stats)
    matchcontent(stats)
    footer()


def profilecontent(stats):

    Kills = stats['Kills']
    Deaths = stats['Deaths']
    Assists = stats['Assists']
    HS = stats['HS']
    Damage = stats['Damage']
    Rounds = stats['Rounds']
    Wins = stats['Wins']
    Matches = stats['Matches']
    AssistRating = stats['AssistRating']
    HSrating = stats['HSrating']
    KillRating = stats['KillRating']
    DamageRating = stats['DamageRating']
    TotalRating = stats['TotalRating']

    section(setup = "start", STARTING_OFFSET_LEFT = 0)

    section(
        title = "",
        stats = [
            ("XMRating", TotalRating, round(TotalRating, 3), "high"),
            (" Kill rating", safediv(KillRating, Matches)*125, round(safediv(KillRating, Matches)*100, 3), "high"),
            (" Damage rating", safediv(DamageRating, Matches)*125, round(safediv(DamageRating, Matches)*100, 3), "high")
        ])

    section(
        title = "Kills",
        stats = [
            (" Total", -100, Kills, "high"),
            (" Kills/Match", safediv(Kills, Matches)/25*100, round(safediv(Kills, Matches), 2), "high"),
            (" Kills/Round", safediv(Kills, Rounds)/1.5*100, round(safediv(Kills, Rounds), 2), "high"),
            (" K/D", safediv(Kills, Deaths)/1.5*100, round(safediv(Kills, Deaths), 2), "high")
        ])

    section(
        title = "Deaths",
        stats = [
            (" Total", -100, Deaths, "high"),
            (" Deaths/Match", safediv(Deaths, Matches)/22*100, round(safediv(Deaths, Matches), 2), "low"),
            (" Deaths/Round", safediv(Deaths, Rounds)/1*100, round(safediv(Deaths, Rounds), 2), "low")
        ])

    section(
        title = "Assists",
        stats = [
            (" Total", safediv(Assists, Rounds)/1*100, Assists, "high"),
            (" Assists/Match", safediv(Assists, Matches)/8*100, round(safediv(Assists, Matches), 2), "high"),
            (" Assists/Round", safediv(Assists, Rounds)/0.4*100, round(safediv(Assists, Rounds), 2), "high"),
        ])

    section(
        title = "",
        stats = [
            (" HS rating", safediv(TotalHSrating, Matches)*100, round(safediv(TotalHSrating, Matches)*100, 3), "high"),
            (" Assist Rating", safediv(TotalAssistRating, Matches)*100, round(safediv(TotalAssistRating, Matches)*100, 3), "high")
        ],
        position = "right")

    section(
        title = "Headshots",
        stats = [
            (" Total", -100, round(Kills*(safediv(HS, Matches)/100)), "high"),
            (" Headshots/Match", safediv(safediv(Kills*HS, Matches)/100, Matches)/20*100, round(safediv(safediv(Kills*HS, Matches)/100, Matches), 2), "high"),
            (" Headshots/Round", safediv(safediv(Kills*HS, Matches)/100, Rounds)/1*100, round(safediv(safediv(Kills*HS, Matches)/100, Rounds), 2), "high"),
            (" Headshot%", safediv(HS, Matches), safediv(HS, Matches), "high")
        ],
        position = "right")

    section(
        title = "Games",
        stats = [
            (" Matches", -100, Matches, "high"),
            (" Wins", -100, Wins, "high"),
            (" WR%", WRcalc()/75*100, WRcalc(), "high")
        ],
        position = "right")

    section(
        title = "Damage",
        stats = [
            (" Total", -100, Damage, "high"),
            (" Damage/Match", safediv(Damage, Matches)/(130*(Rounds/Matches))*100, round(Damage, Matches, 2), "high"),
            (" Damage/Round", safediv(Damage, Rounds)/130*100, round(Damage, Rounds, 2), "high"),
            (" Average/Kill", safediv(Damage, (Kills*125))*100, round(Damage, Kills, 2), "high")
        ],
        position = "right")

    section(setup = "draw")


def profile():
    global TotalExceptions
    global Username, Matches, Kills, HS, Rounds, Damage, Deaths, Assists
    while True:
        print("\033[H\033[J", end="")

        if Matches > 0:
            TotalTotalRating = round(0.4*(round(TotalKillRating/Matches*100, 3))+0.3*(round(TotalDamageRating/Matches*100, 3))+0.2*(round(TotalHSrating/Matches*100, 3))+0.1*(round(TotalAssistRating/Matches*100, 3)), 3)

            stats = {
                "Kills": Kills,
                "Deaths": Deaths,
                "Assists": Assists,
                "HS": HS,
                "Damage": Damage,
                "Rounds": Rounds,
                "Matches": Matches,
                "Wins": Wins,
                "AssistRating": TotalAssistRating,
                "HSrating": TotalHSrating,
                "KillRating": TotalKillRating,
                "DamageRating": TotalDamageRating,
                "TotalRating": TotalTotalRating
                }

            print(f"Name: {Username}")

            profilecontent(stats)
        else:
            print("You do not have any matches yet! Please import matches in the main menu. \n")



        print("c) Change username")
        print("r) Recent matches")
        print("q) Back to the main menu")
        inputprofile = input().lower()

        # Changes the username
        if inputprofile == "c":
            newuser = input("Your new Username will be: ")
            Username = newuser

        elif inputprofile == "xamseccod":
            print("eGFtZXJlbiBtYWRlIHRoaXM=")

        # Shows the list of recently played matches
        elif inputprofile == "r":
            page = 0

            while True:
                print("\033[H\033[J", end="")
                print("Recent matches\n")
                # Shows a list of 15 matches. This is multiplied by the variable "page" to allow the user to see more than
                #  15 matches in this menu

                for i, item in enumerate(GameList[0+(page*15):15+(page*15)]):
                    Colormatches = item
                    values = dict(stritem.split(": ") for stritem in Colormatches.split(", "))
                    # If its a win, make it green. If not, make it red. Then print the number of the match and the appropriate game from the GameList
                    if values["Win"] == "y":
                        print(f" {GREEN}Match {int(i)+(page*15)+1} - {item}{END}")
                    elif values["Win"] == "n":
                        print(f" {RED}Match {int(i)+(page*15)+1} - {item}{END}")
                    else:
                        print(f" Match {int(i)+(page*15)+1} - {item}")


                print(f"\n1 - {len(GameList)}) to view a match")

                # If the GameList contains more than 16 matches
                if len(GameList) > 15:
                    # Shows you the number of matches youre viewing and the total number of matches
                    # if = "Showing 16 - 30 out of 45 matches"
                    # else = "Showing 31 - 45 out of 45 matches"

                    if page*15+15 < len(GameList):
                        print(f"\nShowing {page*15+1} - {page*15+15} out of {len(GameList)} matches\n")
                    else:
                        print(f"\nShowing {page*15+1} - {len(GameList)} out of {len(GameList)} matches\n")

                    print("b) Previous page\nn) Next page")

                print("h) Help")
                print("q) Back to menu")

                leaveinput = input()

                try:
                    # Finds the match youre looking at, translates it to the correct format, and then rates it
                    Getstats = int(leaveinput)

                    if 1 <= Getstats <= len(GameList):
                        Getstats -= 1
                        DeletedMatch = GameList[Getstats]
                        values = dict(stritem.split(": ") for stritem in DeletedMatch.split(", "))

                        # If it doesnt contain a date, pass it without one
                        rating(int(values["K"]), int(values["D"]), int(values["A"]), int(values["HS"]), int(values["DMG"]), int(values["Rounds"]), values["Win"], False, values.get("Date"))

                except Exception:
                    TotalExceptions += 1
                    if leaveinput == "q":
                        break

                    # Go to the next menu if its possible
                    elif leaveinput == "n":
                        if len(GameList) > page*15+15:
                            page += 1
                        else:
                            print("This is the last page.")

                    # Go to the last menu if its possible
                    elif leaveinput == "b":
                        if 0+(page*15) > 0:
                            page -= 1
                        else:
                            print("This is the first page.")

                    # Show the help menu
                    if leaveinput == "h":
                        print("\033[H\033[J", end="")
                        print("Help")
                        print(" K   - Kills")
                        print(" D   - Deaths")
                        print(" A   - Assists")
                        print(" HS  - Headshot percentage")
                        print(" DMG - Damage dealt")
                        print(" Win - If you won (y), lost (n), or drawn (d)")
                        print("Enter anything to exit")
                        input()

        elif inputprofile == "q":
            break


def addmatch():
    global TotalExceptions
    #quitadd means that the user does not want to add a match anymore. Quit Add
    quitadd = False

    while not quitadd:
        # Asks the user for statistics, adds a match to the game list and then shows a rating screen
        print("\033[H\033[J", end="")
        print("Adding a match")
        print("Please put in your statistics of the match")
        print("Or say \"q\" to exit")

        NewKills = NewDeaths = NewAssists = NewHS = NewDamage = NewRounds = NewWin = 0

        try:
            NewKills = int(input("Kills: "))
            NewDeaths = int(input("Deaths: "))
            NewAssists = int(input("Assists: "))
            NewHS = int(input("HS%: "))
            NewDamage = int(input("Damage: "))
            NewRounds = int(input("Rounds: "))

            while True:
                NewWin = input("Did you win? (y/d/n)").lower()

                if NewWin in ["y", "d", "n"]:
                    finished = True
                    break
                elif NewWin == "q":
                    quitadd = True
                    break

            while True:
                if not quitadd:
                    matchsure = input("Are these match details correct? (y/n) ").lower()

                    if matchsure == "y":
                        break
                    elif matchsure == "n" or matchsure == "q":
                        quitadd = True
                        break
            break

        except ValueError:
            TotalExceptions += 1

            char = str(e).split("'")[1]

            # Stop if the user wants to leave
            if char == "q":
                quitadd = True


    if not quitadd:
        rating(NewKills, NewDeaths, NewAssists, NewHS, NewDamage, NewRounds, NewWin, True)
    

def removematch():
    global TotalExceptions
    global Kills, Deaths, Assists, HS, Damage, Rounds, Wins, Losses, Draws, Matches, TotalKillRating, TotalAssistRating, TotalHSrating, TotalDamageRating
    # Asks the user to choose a match to remove, then removes that match
    # This code made me felt like im playing chess against Evil Gotham
    print("\033[H\033[J", end="")
    page = 0
    while True:
        print("\033[H\033[J", end="")
        print("Which match would you like to remove?\n")
        # Shows a list of 15 matches. This is multiplied by the variable "page" to allow the user to see more than
        #  15 matches in this menu
        for i, item in enumerate(GameList[0+(page*15):15+(page*15)]):
            
            Colormatches = item
            values = dict(stritem.split(": ") for stritem in Colormatches.split(", "))
            if values["Win"] == "y":
                print(f" {GREEN}Match {int(i)+(page*15)+1} - {item}{END}")
            elif values["Win"] == "n":
                print(f" {RED}Match {int(i)+(page*15)+1} - {item}{END}")
            else:
                print(f" Match {int(i)+(page*15)+1} - {item}")

        # Shows you the number of matches youre viewing and the total number of matches
        # if = "Showing 16 - 30 out of 45 matches"
        # else = "Showing 31 - 45 out of 45 matches"
        if page*15+15 < len(GameList):
            print(f"\nShowing {page*15+1} - {page*15+15} out of {len(GameList)} matches\n")
        else:
            print(f"\nShowing {page*15+1} - {len(GameList)} out of {len(GameList)} matches\n")
        print(f"1 - {len(GameList)}) to remove a match")
        print("b) Previous page")
        print("n) Next page")
        print("q) Exit to the main menu")
        Chosen1 = input()
        try:
            a = 5
            Chosen = int(Chosen1)
            if 1 <= Chosen <= len(GameList):
                Chosen -= 1
                DeletedMatch = GameList[Chosen]
                # Interesting data structure
                values = dict(stritem.split(": ") for stritem in DeletedMatch.split(", "))
                Kills -= int(values["K"])
                Deaths -= int(values["D"])
                Assists -= int(values["A"])
                HS -= int(values["HS"])
                Damage -= int(values["DMG"])
                Rounds -= int(values["Rounds"])
                Matches -= 1

                if values["Win"] == "y":
                    Wins -= 1
                elif values["Win"] == "n":
                    Losses -= 1
                elif values["Win"] == "draw" or values["Win"] == "d":
                    Draws -= 1
                    
                Newkills = int(values["K"])
                NewDeaths = int(values["D"])
                NewAssists = int(values["A"])
                NewRounds = int(values["Rounds"])
                NewHS = int(values["HS"])
                NewDamage = int(values["DMG"])


                # Removes the stats of the match from the totals. Nothing much to see here.
                if min(safediv(Newkills/(NewRounds*1.25)), 1)*0.4
                    +min(safediv(Newkills/NewDeaths)/1.25, 1)*0.4
                    -min(safediv(NewDeaths/NewRounds), 1)*0.2/2 < 1:

                    TotalKillRating -= min(safediv(Newkills, (NewRounds*1.25)), 1)*0.4
                        +min(safediv(Newkills, NewDeaths)/1.25, 1)*0.4
                        -min(safediv(NewDeaths, NewRounds), 1)*0.2
                else:
                    TotalKillRating -= 1

                if min(safediv(NewAssists/(NewRounds*0.5)), 1)*0.6
                    +min(safediv(NewAssists, (NewAssists+Newkills)), 1)*0.4 < 1:

                    TotalAssistRating -= min(safediv(NewAssists/(NewRounds*0.5)), 1)*0.6
                        +min(safediv(NewAssists, (NewAssists+Newkills)), 1)*0.4

                else:
                    TotalAssistRating -= 1
                if round(int(a)/20*1407, 3) == 0:
                    UnassignedString = "eGFtZXJlbg=="

                if NewHS/100*0.6+min(NewHS/100*safediv(Newkills, Newkills), 1)*0.4 < 1:
                    TotalHSrating -= NewHS/100*0.6+min(NewHS/100*safediv(Newkills, Newkills), 1)*0.4
                else:
                    TotalHSrating -= 1

                if min(safediv(NewDamage/(NewRounds*125)), 1)*0.5
                    +min(safediv(Newkills, (NewRounds*1.25), 1))*0.3
                    +min(safediv(NewDamage, Newkills)/125, 1)*0.2 < 1:

                    TotalDamageRating -= min(safediv(NewDamage/(NewRounds*125)), 1)*0.5
                        +min(safediv(Newkills/(NewRounds)*1.25), 1)*0.3
                        +min(safediv(NewDamage/Newkills)/125, 1)*0.2
                else:
                    TotalDamageRating -= 1
                
                GameList.pop(Chosen)
                print("\033[H\033[J", end="")
        except Exception as e:
            TotalExceptions += 1
            # quits, goes to a new page or goes back a page
            if Chosen1 == "q":
                break
            elif Chosen1 == "n":
                if len(GameList) > page*15+15:
                    page += 1
            elif Chosen1 == "b":
                if 0+(page*15) > 0:
                    page -= 1


def mainmenu():
    while True:
        # Saves and shows the main menu
        save()
        print("\033[H\033[J", end="")
        print(f"Welcome, {BOLD}{Username}{END}")
        if UnsafeSaveFileFlag:
            print(f"{BOLD}There was a problem with your save file. Your progress may not be safely tracked!{END}")
        if Username == "Developer":
            print(f"Exceptions triggered: {TotalExceptions}")
        print("What would you like to do?")
        print("s) Show my profile")
        print("a) Add a match")
        print("r) Remove a match")
        print("q) Quit")


        inputmenu = input("Your Choice: ").lower()

        if inputmenu == "s":
            profile()
        if inputmenu == "a":
            addmatch()
        if inputmenu == "r":
            removematch()
        elif inputmenu == "q":
            sys.exit()


def load(SaveFile = SaveFile):
    global Username, GameList, Kills, Deaths, Assists, HS, WR, Damage, TotalTotalRating, TotalKillRating, TotalAssistRating, TotalHSrating, TotalDamageRating, Rounds, Matches, Wins, Draws, Losses
    if os.path.exists(SaveFile):
        try:
            # Loads all the appropriate variables from the save file
            print("Loading..")
            with open(SaveFile, 'r') as file:
                GameState = json.load(file)
                Username = GameState["Username"]
                Kills = GameState["Kills"]
                Deaths = GameState["Deaths"]  
                Assists = GameState["Assists"]
                HS = GameState["HS"]
                WR = GameState["WR"]
                Damage = GameState["Damage"]
                TotalTotalRating = GameState["TotalTotalRating"]
                TotalKillRating = GameState["TotalKillRating"]
                TotalAssistRating = GameState["TotalAssistRating"]
                TotalHSrating = GameState["TotalHSrating"]
                TotalDamageRating = GameState["TotalDamageRating"]
                Rounds = GameState["Rounds"]
                Matches = GameState["Matches"]
                Wins = GameState["Wins"]
                Draws = GameState["Draws"]
                Losses = GameState["Losses"]
                GameList = GameState["GameList"]
            print("Loaded!")
            return True
        except Exception as e:
            print(f"Error while loading save - {e}")
            time.sleep(0.5)
            return False
            

def save():
    global UnsafeSaveFileFlag
    # Saves all the appropriate variables to the save file
    GameState = {
        "Username": Username,
        "Kills": Kills,
        "Deaths": Deaths,
        "Assists": Assists,
        "HS": HS,
        "WR": WR,
        "Damage": Damage,
        "TotalTotalRating": TotalTotalRating,
        "TotalKillRating": TotalKillRating,
        "TotalAssistRating": TotalAssistRating,
        "TotalHSrating": TotalHSrating,
        "TotalDamageRating": TotalDamageRating,
        "Rounds": Rounds,
        "Matches": Matches,
        "Wins": Wins,
        "Draws": Draws,
        "Losses": Losses,
        "GameList": GameList
    }

    temp = SaveFile + ".xmrn.tmp"
    backup = SaveFile + ".xmrn.backup"


    try:
        with open(temp, 'w') as file:
            json.dump(GameState, file)

        if os.path.exists(SaveFile):
            if validatesave(SaveFile):
                shutil.copy2(SaveFile, backup)
            else:
                UnsafeSaveFileFlag = True

        os.replace(temp, SaveFile)

        UnsafeSaveFileFlag = False

    except (OSError, TypeError, ValueError) as e:
        UnsafeSaveFileFlag = True
        print(f"Error while saving: {e}")

        if os.path.exists(temp):
            os.remove(temp)

def validatesave(path):
    try:
        with open(path, "r") as file:
            data = json.load(file)

        requiredkeys = [
            "Username", "Kills", "Deaths", "Assists",
            "HS", "WR", "Damage", "TotalTotalRating",
            "TotalKillRating", "TotalAssistRating",
            "TotalHSrating", "TotalDamageRating",
            "Rounds", "Matches", "Wins", "Draws",
            "Losses", "GameList"
        ]

        return all(key in data for key in requiredkeys)

    except (OSError, json.JSONDecodeError, TypeError):
        return False

def start():
    global Username
    print("\033[H\033[J", end="")
    # Starts the script. If the save file exists, it loads and puts you to the main menu, else, it prompts you to register
    backup = SaveFile + ".xmrn.backup"
    if os.path.exists(SaveFile):
        if not load():
            load_backup = input("Your save seems to be malformed. Do you wish to load a backup? (y/n)")
            match load_backup:
                case "y":
                    if not load(backup):
                        print("Backup could not be loaded.")
                        ignorefile = input("Ignore loaded file? (y/n)")
                        if ignorefile == "y":
                            Username = "?"
                            mainmenu()
                    else:
                        mainmenu()

        else:
            mainmenu()
    else:
        register()
        mainmenu()


start()
