"Fruit machine simulator , sort of"
#Made by Ellison Thum-Park
"READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   "
#READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   #
"READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   READ BEFORE PLAYING   "
#Welcome to Fruits.py, a fun project(?) that I was working on through high school, and hopefully am still updating it(I will refer to this project as either 'Fruit machine simulator sort of' or 'Fruits.py' thought)
"A few words of warning"
#>This project is heavily unoptimised, and uses way more space than required
">in addition to that, there is a whole ''update log'' thing that exists at the end of the code, which is all comments that increase the file size, so feel free to delete that"
#>There are also a few references that only I will understand, so please ignore anything you don't understand for naming(eg InAp variable)
">Also, this whole chunk of code is not even realy a fruit machine simulator anymore :/"
#>This code probably contains tons of logic errors and probably won't do everything as described
"Gaming Help/Tips"
#Welcome to Fruits.py, the fruit machine simulator, sort of
"You will start with a message telling you to input coins"
#Please enter an integer over 10, as it costs 10 coins to play
"You can then enter p to play, do not worry about caps or non caps"
#It costs 10 coins to play , so if you win 50 coins in 1 round, it will increase what you had before by 40 as 50 - 10 = 40
"If it feels too slow you can enter fm to enter fastmode"
#You can also enter ap to enter autoplay
"You will need to enter the amount of rounds afterwards"
#One final tip, you can enter o to see more inputs and what they do or enter guide for more tips
"One last thing- If you want to use any of the code that's fine,although I don't think i'm that skilled at that."
#Now that you have read the reading, you can start to play  :)
"(also you can delete this line and all above to save space if you like as this is all just comments)"

##############################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################
"############################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################"
##############################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################
"CONFIGS"
"you can confugure your options here to personalise your game :)"
Config_Guide_Enabled = True #(True/False) Deafult: True
"Enables the guide mechanic, disable to make the game load quicker"
Config_Loading_Texts = True #(True/False) Deafult: True
"Enable loading texts so loading is not as boring, disable to load quicker"
Config_Art = True #(True/False) Deafult: True
"Enables art mode (usless if you don't use it),disable to load quicker"
"END OF CONFIGS"

"-------------------------------------------------------------"
#--->Start of Code (comments will lower in effort from here on out"
"-------------------------------------------------------------"

#startup

"startup messages"
if Config_Loading_Texts == True:
    print("Fruit machine simulator")
    print("only 10 coins a play!")
    print("I don't know if this can even be called a fruit machine simulator anymore!")
    print("NOW LOADING...")

"start loading"
if Config_Loading_Texts == True:
    print("loading: ")
    print("loading: libraries")

"libraries"
import random
import time
if Config_Loading_Texts == True:
    print("loading: text lists")
"lists"
sploosh =['Good luck and have fun','Skill issue','over 90% of gamblers quit before they win big','Is today your lucky day?',"don't try this at home kids",'You just gained 0 Coins','mabye today you might win big','To this day, no one still understands what the meaning of this message is','╠╣',"Let's go gambling",'Now with splash texts','Now with this message','now with roulette','Will you get the elusive 11th chance???',"your lucky symbol this time is: 'Cherry'","your lucky symbol this time is: 'Lemon'","your lucky symbol this time is: 'Orange","your lucky symbol this time is: 'Apple'","your lucky symbol this time is: '£'","your lucky symbol this time is: '⁜'","your lucky symbol this time is: '※'","your lucky symbol this time is: 'Bean'","your lucky symbol this time is: 'Double Bean'","your lucky symbol this time is: 'Triple Bean'","your lucky symbol this time is: ':c'","your lucky symbol this time is: '▶trinagle'","your lucky symbol this time is: '■'","your lucky symbol this time is: █████████","not suitable for children below the age of 0","You found the SUPER SUPER RARE(not really)  splash text","now with hidden different gamemodes"]
if Config_Loading_Texts == True:
    room =['we are getting the game ready for you, please be paitient','did you know that the 10 chances bonus has a rare 1/121 chance 11th chance!','thank you for waiting, we will finish loading soon','I hope you win big','the roulette bonus gives a random from 1-10 Coins',"did you know the ':c' can be rerolled with a bonus",'this game has no save data, so make sure to be careful and record your Coins if you quit','your loyalty does not save','"do not turn off or you will risk corrupting your save data"...wait there isn\'t any!','You are now position <"1"> in the queue, we will tell you when we are ready *WAITING ROOM MUSIC*','Loading may take some time on slower devices, please do not worry if the loading takes too long','there is a hardmode if you do not enter an integer (above 0) a lot of times, but why would you want to do that?','while you wait, why not try to think of different things','when you have good luck on your side, the Coin output might just give you free Coins','remember to stay hydrated(or don\'t, it is not my liability)','now loading','you are over 0% of the way there','please do not get angry at the long loading times','secret bonus feature','this loading screen is not clickbait','your loading screen is different each time','loading','did you know that there are unique gamemodes, you can try to test how to get it, good luck finding them :)','if the loading takes so long you can read until the end of this line your device might be a little slow.',]
    print("loading: text list dependancies")
"variables used to reference the length of the list, required here for the waiting messages"
Qsploosh = len(sploosh)-1
Qroom = len(room)-1
if Config_Loading_Texts == True:
    print(room[random.randint(0,Qroom)])
    print("loading: slots")

"list"
slots =['Cherry','Cherry','Cherry','Cherry','Cherry','Cherry','Cherry','Double Cherry','Double Cherry','Triple Cherry','Lemon','Lemon','Orange','Orange','Apple','£','⁜','⁜','※','※','Bean','Bean','Bean','Double Bean','Triple Bean',':c',':c','▶trinagle','■','Coin']
"for reference"
Qslots = len(slots)-1
if Config_Loading_Texts == True:
    print(room[random.randint(0,Qroom)])
    print("loading: variables")

"Currencies Variables , eg Coins/loyalty"
Coins = 0
TriStr = 0            
Loyalty=0        
if Config_Loading_Texts == True:
    print(room[random.randint(0,Qroom)])

"Customisation Variables, eg fastmode(toggles)"
LX=False                          
FastMd = False    
FastM = False      
OneLiner = False
AltBon=False      
ArtMode =False  
TrueArt = False    
if Config_Loading_Texts == True:
    print(room[random.randint(0,Qroom)])

"In Play Variables, eg S1"

S1 =""
S2 =""
S3 =""
Ap= 0
InAp = False

"Bonuses Variables, eg roulette"
roul=1            
bonus11=11        
Irritation = 0          
pressenter =""
pog=""
if Config_Loading_Texts == True:
    print(room[random.randint(0,Qroom)])

"Nut Variables"
Bhealth = 0
Yhealth = 0
Action = 0
VAction = False
ADmg = 0
nCli = 0
NAction = 0
BP2 = False
Charge = False
Ruler = 0
if Config_Loading_Texts == True:
    print(room[random.randint(0,Qroom)])

"Misc Variables"
Hardmode =False  
Q = False          
Inp=""
Gnp = ""
auegh = 0
LUpgrade = 0
if Config_Loading_Texts == True:
    print(room[random.randint(0,Qroom)])

"Gamemode Variables"

GameMD =""

"Ellison"
EllisonDisplayDebug = False
EllisonBonusChoice = 0
EllisonDebugChoice = 0

"Charlie"
"CURRENTLY NO VARIABLES HERE"

"William"
WilliamHP = 100
WilliamERROR = 0
WilliamSkills = False

print(room[random.randint(0,Qroom)])

"guide"
if Config_Guide_Enabled == True:
    if Config_Loading_Texts == True:
        print("loading: Guide")

    def Guide_Frontpage():
        print(" Welcome to the Guide ")
        print("last updated: Guide update")
        print("you are now in the guide, where you can find out information on how to play")
        print("Here are some things you can do to get yourself started")
        print("enter 'TUTORIAL' to get a tutorial page")
        print("enter 'VALUES' to see how much symbols are worth")

    def Guide_Tutorial():
        print("Welcome to the tutorial Last updated: Guide update")
        print("This is an overall guide to how things work")
        print("Here are some inputs to use to enter more specific guides")
        print("enter 'GETTING STARTED' for a beginner tutorial")
        print("enter 'INPUTS' for the most useful inputs")

    def Guide_Getting_Started():
        print("This is the tutorial of getting started")
        print("(you cannot do this until you exit the guide(by just pressing enter)")
        print("To start, you would first off enter the amount of coins(you have already done this) and press enter")
        print("it says to input 'P' to play (inputs are not case sensitive, do not worry), this will roll 3 slots")
        print("it usually costs 10 Coins to play, so if you earn 10 Coins in 1 go, you break even")
        print("you can earn Coins by having 2 or 3 slots the same , or by other means")
        print("enter 'HOW TO GET COINS' for a more detailed explination")
        print("if you run out of Coins , or have less than 10, it quits")
        print("pressing 'Q' will quit the slot machine usually")

    def Guide_How_To_Get_Coins():
        print("Here is how to get coins, there are 2 main options")
        print("You can gain coins from having 2/3 slots being the same")
        print("enter 'VALUES' to see what each symbol is worth")
        print("You can also gain coins from bonuses")
        print("Here are a few examples of bonuses:")
        print("Getting a single symbol, a double of the identical symbol, and a triple of the identical symbol")
        print("Getting a Coin symbol")
        print("and many more, most bonuses will trigger before the slots, but some after")

    def Guide_Inputs():
        print("Here are the most helpful inputs:")
        print("'P', this causes you to play one round")
        print("'O', this will show you more inputs")
        print("'FM', this will speed up the waiting times,use again for even faster and disable with 'DFM'")
        print("'OL', this causes symbols to display on one line, disable with 'DOL'")
        print("'Ap', this causes you to autoplay an amount of rounds according to next input(enter an integer)")

    def Guide_Values():
        print("As of the Guide update, there are 16 different symbols")
        print("Key: Symbol|2 Slots Value|3 Slots Value")
        print("       Cherry| 10|25\nDouble Cherry| 20|50\nTriple Cherry| 30|75\n        Lemon| 50|100\n       Orange| 50|100\n        Apple| 75|150\n            £| 50|100\n            ⁜| 10|25\n           ※| 10|25\n         Bean| 25|50\n  Double Bean| 50|100\n  Triple Bean|100|200\n           :c|  1|2\n    ▶trinagle|100|1000\n            ■| 15|30\n         Coin|  0|0\n")
    if Config_Loading_Texts == True:
        print(room[random.randint(0,Qroom)])

"credits"
if Config_Loading_Texts == True:
    print("loading: Credits")

def Credits():
    print("Fruit machine simulator... sort of Credits")
    time.sleep(0.5)
    print("Code:")
    time.sleep(0.1)
    print(" Ellison Thum-Park : over 99%")
    time.sleep(0.1)
    print(" Charlie Wells: 'end=\"          \"'")
    time.sleep(0.5)
    print("Ideas")
    time.sleep(0.1)
    print(" Ellison Thum-Park")
    time.sleep(0.1)
    print(" Charlie Wells")
    time.sleep(0.1)
    print(" William Horan")
    time.sleep(0.5)
    print("Test Players")
    time.sleep(0.1)
    print(" Charlie Wells")
    time.sleep(0.1)
    print(" William Horan")
    time.sleep(0.1)
    print(" Jaxon Moorhouse")
    time.sleep(0.5)
    print("Special thanks")
    time.sleep(0.1)
    print(" Lisa Fitzpatrick , for allowing me to use the room/computer at break/before school ")
    time.sleep(0.1)
    print(" Paul Williams , for teaching computer science and how to code in python")
    time.sleep(0.1)
    print("and also thank you to all of my fellow gambling addicts, here's to hoping you win big!")
    time.sleep(0.2)
    print("seriously though, please don't get addicted to gambling, it is tempting, but you will end up worse off than before")
if Config_Art == True:
    if Config_Loading_Texts == True:
        print(room[random.randint(0,Qroom)])
        print("loading: art")

    "secret art"
    def title():
        print("░███░██░░█░█░███░███░███░")
        print("░█░░░█░█░█░█░░█░░░█░░█░░░")
        print("░██░░██░░█░█░░█░░░█░░███░")
        print("░█░░░█░█░█░█░░█░░░█░░░░█░")
        print("░█░░░█░█░███░███░░█░░███░")
    def Cherry():
        print("░░░░█")
        print("░░██░")
        print("██░█░")
        print("██░██")
        print("░░░██")
        print("Cherry")
    def Double_Cherry():
        print("░░█░░")
        print("░██░░")
        print("█░█░█")
        print("░░░██")
        print("░░█░█")
        print("Double Cherry")
    def Triple_Cherry():
        print("░█░░█")
        print("██░██")
        print("░░░█░")
        print("░░██░")
        print("░█░█░")
        print("Triple Cherry")
    def Lemon():
        print("░░░░░")
        print("░███░")
        print("█████")
        print("░███░")
        print("░░░░░")
        print("Lemon")
    def Orange():
        print("░███░")
        print("█████")
        print("█████")
        print("█████")
        print("░███░")
        print("Orange")
    def Apple():
        print("░░██░")
        print("░░█░░")
        print("░███░")
        print("░███░")
        print("░███░")
        print("Apple")
    def Pound():
        print("░░██░")
        print("░█░░█")
        print("███░░")
        print("░█░░░")
        print("█████")
        print("£")
    def TTTOrth():
        print("█░█░█")
        print("░░█░░")
        print("█████")
        print("░░█░░")
        print("█░█░█")
        print("⁜")
    def TTTDiag():
        print("█░█░█")
        print("░█░█░")
        print("█░█░█")
        print("░█░█░")
        print("█░█░█")
        print("※")
    def Bean():
        print("░░░░░")
        print("██░██")
        print("█████")
        print("░███░")
        print("░░░░░")
        print("Bean")
    def Double_Bean():
        print("█░█░░")
        print("███░░")
        print("░░░░░")
        print("░░█░█")
        print("░░███")
        print("Double Bean")
    def Triple_Bean():
        print("█░█░█")
        print("█████")
        print("░░░░░")
        print("░█░█░")
        print("░███░")
        print("Triple Bean")
    def Sad():
        print("░░░░█")
        print("█░░█░")
        print("░░░█░")
        print("█░░█░")
        print("░░░░█")
        print(":c")
    def Triangefunny():
        print("█░░░░")
        print("███░░")
        print("█████")
        print("███░░")
        print("█░░░░")
        print("▶trinagle")
    def Square():
        print("░░░░░")
        print("░███░")
        print("░███░")
        print("░███░")
        print("░░░░░")
        print("■")
       
    if Config_Loading_Texts == True:
        print(room[random.randint(0,Qroom)])

    "regular art( for classic font)"
    def Truetitle():
        print("░░█████░░█████░░░██░░░██░░████████░░████████░░░██████░░")
        print("░░██░░░░░██░░██░░██░░░██░░░░░██░░░░░░░░██░░░░░██░░░░░░░")
        print("░░████░░░█████░░░██░░░██░░░░░██░░░░░░░░██░░░░░░████░░░░")
        print("░░██░░░░░██░░██░░██░░░██░░░░░██░░░░░░░░██░░░░░░░░░██░░░")
        print("░░██░░░░░██░░██░░░█████░░░████████░░░░░██░░░░░██████░░░")
    def TrueCherry():
        print("░░░░███░░░░")
        print("░░░██░██░░░")
        print("░███░░░███░")
        print("█████░█████")
        print("░███░░░███░")
        print("Cherry")
    def TrueDouble_Cherry():
        print("░░██░░░░░░░")
        print("░█░██░░░░░░")
        print("██░█░░░██░░")
        print("░░░░░░█░██░")
        print("░░░░░██░█░░")
        print("Double Cherry")
    def TrueTriple_Cherry():
        print("░░██░░░░██░")
        print("░█░██░░█░██")
        print("██░█░░██░█░")
        print("░░░░░█░░░░░")
        print("░░░░█░█░░░░")
        print("Triple Cherry")
    def TrueLemon():
        print("░░░░░░░░░░░")
        print("░░███████░░")
        print("███████████")
        print("░░███████░░")
        print("░░░░░░░░░░░")
        print("Lemon")
    def TrueOrange():
        print("░░░░███░░░░")
        print("░░███████░░")
        print("░█████████░")
        print("░░███████░░")
        print("░░░░███░░░░")
        print("Orange")
    def TrueApple():
        print("░░░░░█░░░░░")
        print("░░░█████░░░")
        print("░░███████░░")
        print("░░███████░░")
        print("░░░█████░░░")
        print("Apple")
    def TruePound():
        print("░░███████░░")
        print("░█░░░░░░░█░")
        print("████████░░░")
        print("░█░░░░░░░░░")
        print("███████████")
        print("£")
    def TrueTTTOrth():
        print("█░░░░█░░░░█")
        print("░░░░░█░░░░░")
        print("███████████")
        print("░░░░░█░░░░░")
        print("█░░░░█░░░░█")
        print("⁜")
    def TrueTTTDiag():
        print("███░░█░░███")
        print("░░░██░██░░░")
        print("██░░░█░░░██")
        print("░░░██░██░░░")
        print("███░░█░░███")
        print("※")
    def TrueBean():
        print("░░░░░░░░░░░")
        print("░███░░░███░")
        print("░░███████░░")
        print("░░░░███░░░░")
        print("░░░░░░░░░░░")
        print("Bean")
    def TrueDouble_Bean():
        print("███░███░░░░")
        print("░░███░░░░░░")
        print("░░░░░░░░░░░")
        print("░░░░███░███")
        print("░░░░░░███░░")
        print("Double Bean")
    def TrueTriple_Bean():
        print("████░░░████")
        print("░██░░░░░██░")
        print("░░░░░░░░░░░")
        print("░░███░███░░")
        print("░░░░███░░░░")
        print("Triple Bean")
    def TrueSad():
        print("░░░░░░░░███")
        print("░░██░░░██░░")
        print("░░░░░░░██░░")
        print("░░██░░░██░░")
        print("░░░░░░░░███")
        print(":c")
    def TrueTriangefunny():
        print("██░░░░░░░░░")
        print("█████░░░░░░")
        print("████████░░░")
        print("█████░░░░░░")
        print("██░░░░░░░░░")
        print("▶trinagle")
    def TrueSquare():
        print("░░░░░░░░░░░")
        print("░░███████░░")
        print("░░███████░░")
        print("░░███████░░")
        print("░░░░░░░░░░░")
        print("■")
if Config_Loading_Texts == True:    
    print(room[random.randint(0,Qroom)])
    print("loading complete")


"easter egg message"
if Config_Loading_Texts == True:
    print("loading:easter egg loading message, oh wait this is it")
"gap as when loading is complete, you cant see messages(unless you scroll upwards)"
if Config_Loading_Texts == True:
    for auegh in range(0,100):
        print("")
"loading complete"


"-----------------------------Code properly starts here----------------------------------"

"display a freindly message to show that the program works"
print("Fruit machine simulator")
print("only 10 coins a play!")
print(sploosh[random.randint(0,Qsploosh)])
"get input of coins, possible to enable hardmode"
while Coins == 0:
    if Irritation ==40:
        print("you are about to enter hardmode")
    if Irritation > 50 and Irritation <500:
         print("HARDMODE ON")
         time.sleep(1)
         Hardmode = True
         Irritation =500
    else:
        try:
            "enter an input"
            if Hardmode ==False:
                    Coins = int(input("how many coins do you have?"))
                    if Coins <0:
                        Coins=0
                    if Coins == 0:
                        print("please enter an integer above 0")
                        Irritation = Irritation +1
            else:
                "enter an input while hardmode is on"
                Coins = int(input("enter your Coins"))
                if Coins <0:
                    Coins=0
                if Coins == 0:
                    print("above 0")
        except:
            if Hardmode == False:
                print("please enter an integer")
                Irritation = Irritation +1
            else:
                print("integer")

"enters (if hardmode is on) Hardmode junk"
if Hardmode == True:
    for auegh in range (0,Qslots):
        slots.insert(0,'█████████')
   
"------------------------------Game happening now----------------------------------"
while Coins >= 10 and Q ==False:
    "assign Inp to prevent crash/to allow you to input"
    Inp = "Bean"
    "to request input"
    while Inp != "Q" and Inp != "P":
        if Ap <1:
            print("you are currently on",Coins,"coins")
            if Hardmode == False:
                if GameMD == "William":
                    print("you are on",WilliamHP,"amount of HP")
                "true input"
                Inp = input("Enter 'P' to play or 'Q' to quit:\n or enter 'O' for other inputs\n or enter 'GUIDE' for a guide\n>")
            else:
                "hardmode input"
                Inp = input("'P' to play or \n enter 'O' for other inputs\n>")
                Loyalty = -9999999999999
                if Inp == 'q' or Inp =='Q':
                    Inp ='O'
                    print("you did not quit")
        else:
            "autoplay schedule"
            if Ap >0:
                InAp = True
            else:
                InAp = False
            Ap=Ap-1
            Inp ="P"
            print("you have",Coins,"Number of coins,and",Ap,"number of autoplays left")
        "makes it not case sensitive"
        Inp = Inp.upper()
        "other inputs(not the basic ones)"
        if  Inp != "Q" and Inp != "P":
            if Inp == "FASTMODE" or Inp =="FM":
               if FastM == True:
                   print("SUPERFASTMODE ON")
                   FastMd = True
               else:
                    FastM = True
                    print("FASTMODE ON")
            elif Inp =="OL":
                print("one line mode on")
                OneLiner =True
            elif Inp == "AP":
                Ap = int(input("how many plays"))
            elif Inp == "L":
                if Hardmode == False:
                    print("your current loyalty is :\n",Loyalty)
                else:
                    print("your PERMANANT loyaty is:\n",Loyalty)
            elif Inp == "O":
                if Hardmode ==False:
                    print("Here is a list of inputs:\n'ALB'- alternate bonus mode(enable/disable)\n'AP'- autoplay(enter how much after)\n'ART'-enable/disable art mode(does not work with one line mode,sorry)\n'C'-Credits\n'DFM'-Disable fastmode\n'DOL'-Disable one line mode\n'FM'-fastmode(enable/ENABLE)\n'L'-View loyalty\n'LX'-Loyalty exchange\n'O'-other inputs(wow never knew this)\n'OL'-one line mode(enable)\n'P'-play\n'Q'-Quit (nooo)\n'S'-display a random splash text")
                else:
                    print("other inputs \n>")
                    print("You know the inputs, right.")
            elif Inp == "ALB":
                if Hardmode ==False:
                    if AltBon==False:
                        print("enabling alternate bonus mode\n do note,however, bonuses that directly award Coins CANNOT be SOLD")
                        AltBon=True
                    else:
                        AltBon=False
                        print("disabling alternate bonus mode")
                else:
                    print("You don't have any bonuses anyway, why bother?")
            elif Inp =="LX":
                if LX ==False:
                    if Hardmode ==False:
                        print("enabling the loyaty exchange system, spins now cost 8, instead of 10\n(if below 10, you still get kicked, do keep that in mind)\n you do keep current loyalty though :)")
                    else:
                        print("trying to enable the overpowed mechanic, are we?")
                    LX = True
                else:
                    LX = False
                    if Hardmode ==False:
                        print("back to earning loyalty")
                    else:
                        print("did it help?")
            elif Inp =="DFM":
                if FastM ==False and FastMd==False:
                    print("fast mode is not  currently on!")
                else:
                    print("disabling fastmode")
                FastM = False
                FastMd=False
            elif Inp =="DOL":
                if OneLiner ==False:
                    print("one line mode isn't currently on!")
                else:
                    print("disabling one line mode")
                    OneLiner= False
            elif Inp =="S":
                if Hardmode ==False:
                    print(sploosh[random.randint(0,Qsploosh)])
                else:
                    print("█████████████████")
            elif Inp =="C":
                Credits()
            elif Inp == "SECRETART":
                if Config_Art == True:
                    if ArtMode == False:
                        print("enabling artmode\n Recommended font: 'Bahnschrift SemiBold Condensed'")
                        title()
                        ArtMode = True
                    else:
                        print("disabling secret artmode")
                        ArtMode =False
                else:
                    print("you disabled art in the configs")
            elif Inp == "ART":
                if Config_Art == True:
                    if TrueArt == False:
                        TrueArt = True
                        print(" enabling artmode")
                        Truetitle()
                    else:
                        print(" disabling artmode")
                        TrueArt = False
                else:
                    print("you disabled art in the configs")
            elif  Inp =="GAMEMODE":
                if GameMD =="":
                    GameMD = input("Which gamemode prompts?\nThese are fun modes and you should not register them if you are tracking high score\n>")
                    if Hardmode == True and GameMD != "Ellison":
                        GameMD ="invalid"
                        print("you cannot enable multiple gamemodes, sorry")
                    if GameMD == "Ellison" and EllisonDisplayDebug == False:
                        EllisonDisplayDebug = True
                        print("Ellison's gamemode prompts are for debugging\nInputs:\n'Debug' is for running bonuses(eg if one would cause a crash)and setting Coins/Loyalty")
                    elif GameMD == "William" and WilliamSkills == False:
                        WilliamSkills = True
                        print("Skill issue time")
                    else:
                        print("you have chosen none")
                else:
                    print("you already have chosen")
            elif Inp =="DEBUG" and GameMD == "Ellison":
                try:
                    EllisonDebugChoice = int(input("Which debug:\n1: Bonuses\n2:Coins\n3:Loyalty\n>"))
                    if EllisonDebugChoice == 1:
                        try:
                            EllisonBonusChoice =int(input("which bonus to test:\n1:Reroll Sad\n2:Trinagle bonus\n3:Clickbait\n4:Roulette\n5:10 Chances\n>"))
                        except:
                            print("Not an integer")
                    elif EllisonDebugChoice == 2:
                        try:
                            Coins = int(input("enter the amount of Coins"))
                        except:
                            print("Not an integer")
                    elif EllisonDebugChoice == 3:
                        try:
                            Loyalty = int(input("enter the amount of Loyalty"))
                        except:
                            print("Not an integer")
                except:
                    print("Something went wrong, try inputting an integer next time")
            elif Inp =="DEBUG" and GameMD != "Ellison":
                print("you are not doing debugs right now")
            elif Inp == "GUIDE":
                if Config_Guide_Enabled == True:
                    Gnp = "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
                    Guide_Frontpage()
                    while Gnp != "":
                        print("enter any invalid input to return to frontpage, or just press enter to exit guide")
                        Gnp = input(">")
                        Gnp = Gnp.upper()
                        if Gnp == "VALUES":
                            Guide_Values()
                        elif Gnp == "TUTORIAL":
                            Guide_Tutorial()
                        elif Gnp == "GETTING STARTED":
                            Guide_Getting_Started()
                        elif Gnp == "HOW TO GET COINS":
                            Guide_How_To_Get_Coins()
                        elif Gnp == "INPUTS":
                            Guide_Inputs()
                        else:
                            if Gnp == "":
                                print("exiting")
                            else:
                                print("invalid, returning to frontpage:\n(to exit just do not input and just press enter)")
                                Guide_Frontpage()
                else:
                    print("Guide is disabled, it would crash if you did this")
            else:
                if Hardmode ==False:
                    print("invalid input")
                else:
                    print("invalid ")
    if Inp == "Q":              
        "makes it skip the play part"
        Q = True
        "display quit message"
        print("Quitting the simulator,you had",Coins,"amount of coins")
        print("Have a nice day")
    else:                              
        if LX ==False:
            "loyalty"
            Loyalty = Loyalty + 1
            if Loyalty >= 10 and LUpgrade ==0:
                LUpgrade = 1
                time.sleep(0.25)
                print("rerolling :c bonus unlocked :)")
                time.sleep(0.5)
            elif Loyalty >= 25 and LUpgrade == 1:
                LUpgrade = 2
                time.sleep(0.1)
                print("1 'Cherry' has been upgraded into a 'Lemon'")
                slots.insert(6,'Lemon')
                del slots [0]
                time.sleep(0.25)
            elif Loyalty >= 50 and LUpgrade ==2:
                LUpgrade = 3
                time.sleep(0.1)
                print(" 1 ':c' has been upgraded into a 'Cherry'")
                del slots[26]
                slots.insert(0,'Cherry')
                time.sleep(0.25)
            elif Loyalty >= 75 and LUpgrade ==3:
                LUpgrade =4
                time.sleep(0.25)
                print("roulette bonus has been unlocked")
                time.sleep(0.5)
            elif Loyalty >= 100 and LUpgrade ==4:
                LUpgrade = 5
                time.sleep(0.25)
                print(" the 10 chances bonus has been unlocked")
                time.sleep(0.5)
        else:
            "loyalty exchange"
            if Hardmode ==False:
                Coins=Coins+2
            else:
                "hardmode display message"
                print("Sorry, but the exchange is closed right now")
        "charges the player"
        Coins = Coins - 10
        "rolls random numbers to the slots"
        S1=slots[random.randint(0,Qslots)]
        S2=slots[random.randint(0,Qslots)]
        S3=slots[random.randint(0,Qslots)]
        if GameMD == "William":
            if random.randint(1,250) == 1:
                time.sleep(1)
                print("Square of death")
                print("■")
                WilliamHP = "-infinity"
                while True:
                    time.sleep(1)
                    if random.randint(1,10) == 1:
                        if WilliamERROR<10:
                            print("ERROR")
                        else:
                            print("theendisnever")
                        WilliamERROR = WilliamERROR+random.randint(1,5)
                    if WilliamERROR > 25:
                        while True:
                            print("THEENDISNEVER")
                       
        "bonuses(now defined), some affect slot results and so are placed after"
       
        if Loyalty >= 10 or EllisonBonusChoice == 1:
            if random.randint(1,50) ==1 or EllisonBonusChoice == 1:
                if AltBon ==False:
                    NC =True
                    time.sleep(0.5)
                    print(" rerolling all ':c' bonus:")
                    if S1 == ":c":
                        print("Slot one was a ':c', rerolling:")
                        NC = False
                        S1 = slots[random.randint(0,Qslots)]
                    else:
                        print("Slot one was not a ':c'")
                    if S2 ==":c":
                        print("Slot two was a ':c', rerolling:")
                        NC = False
                        S2 = slots[random.randint(0,Qslots)]
                    else:
                        print("Slot two was not a ':c'")
                    if S3 == ":c":
                        print("Slot three was a ':c', rerolling:")
                        NC = False
                        S3 = slots[random.randint(0,Qslots)]
                    else:
                        print("Slot three was not a ':c'")
                    if NC == True:
                        print("there were no ':c' to reroll, so +10 Coins and +1 loyalty instead")
                        Coins = Coins +10
                        Loyalty = Loyalty +1
                else:
                    time.sleep(0.5)
                    print("SOLD rerolling ':c' bonus for 15 Coins")
                    Coins=Coins+15
        if random.randint(1,1000) == 1 or EllisonBonusChoice == 2:
                if AltBon ==False and Hardmode ==False:
                    time.sleep(1)                        
                    print(" trinagle bonus: TRINAGLE RATE UP (and free 10 Loyalty)")
                    Loyalty = Loyalty+10
                    if Loyalty >= 100:
                        TrC= random.randint(1,4)
                    else:
                        TrC = random.randint(1,3)
                    if TrC ==1:
                        S1="▶trinagle"
                    elif TrC ==2:
                        S2="▶trinagle"
                    elif TrC ==3:
                        S3="▶trinagle"
                    else:                                    
                        S1="▶trinagle"
                        S3="▶trinagle"
                        print("you got the rare 1/4 chance double ▶trinagle bonus!")
                    time.sleep(0.5)
                else:
                    if Hardmode ==False:
                        time.sleep(0.5)
                        print("SOLD ▶trinagle bonus for 50 coins and +10 Loyalty")
                        Coins=Coins+50
                        Loyalty = Loyalty+10
                        time.sleep(0.5)
                    else:
                        time.sleep(1)
                        print("no ▶trinagle bonuses for you, sorry.")
                        time.sleep(1)

        if random.randint(1,98765432101234567890) == 1 or EllisonBonusChoice == 3:
                    if AltBon==True:
                        print("cannot be SOLD")
                    time.sleep(1)                                                  
                    print("FREEE MONEYS 1234567890 :O POGGGGGGGG!!!!!!!!!!!!!!!!!!!!!!! 'I jUST PLAYED THis Slot MAchinE aNd Won SOMe FREE MONEYs   ------>(1234567890)' NOT CLICKBAIT OOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO :O POGGGGGG!!!!!!!!!!!! WOW")
                    if Hardmode ==False:
                        Coins = Coins +1234567890
                    else:
                        time.sleep(1)
                        print("oh, it was just clickbait")
                        time.sleep(1)
                    pog = input("press [ENTER] to continue \n>")
                    pog = "True"
        if Loyalty >=75 or EllisonBonusChoice ==4:
            if random.randint(1,77) == 77 or EllisonBonusChoice == 4:
                    if AltBon ==True:
                        time.sleep(0.1)
                        print("sold the roulette bonus for 4 Coins")
                        Coins =Coins+4
                    else:
                        time.sleep(0.1)
                        print("roulette spin for random 1 - 10 Coins bonus:")
                        roul=0
                        for roulettespin in range(random.randint(10,20)):
                            if FastM==False:
                                time.sleep(0.1)
                            if roul==10:
                                roul=1
                            else:
                                roul=roul+1
                            print(roul)
                        time.sleep(0.3)
                        print("the roulette stopped on",roul,"Coins, you gained",roul,"Coins!")
                        Coins=Coins+roul
        if Loyalty >=100 or EllisonBonusChoice == 5:
            if random.randint(1,100)==10or EllisonBonusChoice == 5:
                    if AltBon == True:
                        time.sleep(0.1)
                        print("sold the 10 chances bonus for 10 Coins")
                        Coins=Coins+10
                        time.sleep(0.1)
                    else:
                        time.sleep(0.1)
                        print("the 10 chances bonus happens")
                        for c in range(10):
                            if FastM == False:
                                time.sleep(0.1)
                            if random.randint(1,10)==10:
                                print("a chance suceeds, +10 Coins")
                                Coins=Coins+10
                            else:
                                print("a chance fails")
                            if FastM == False:
                                time.sleep(0.1)
                        if random.randint(1,121) == 11:
                            time.sleep(0.4)
                            print("an 11th chance happens,this gives from 11 to 121 Coins")
                            bonus11=random.randint(1,11)*11
                            print("you gained",bonus11,"Coins")
                            Coins=Coins+bonus11
                            time.sleep(0.4)
                        time.sleep(0.1)
                       
        if Inp == "P":
            EllisonBonusChoice = 0
        "End of bonuses"
       
#########################################Print off#######################################################
       
        SRes = S1+" "+S2+" "+S3
        if OneLiner == False:
            print("Slot 1 is:")
        else:
            print("slots are:")
        if OneLiner == False:
            if FastMd == False:
                if FastM == False:
                    time.sleep(1.5)
                else:
                    time.sleep(0.5)
            if ArtMode == False:
                print("")
            else:
                if S1 == "Cherry":
                    Cherry()
                elif S1 == "Double Cherry":
                    Double_Cherry()
                elif S1 == "Triple Cherry":
                    Triple_Cherry()
                elif S1 == "Lemon":
                    Lemon()
                elif S1 == "Orange":
                    Orange()
                elif S1 == "Apple":
                    Apple()
                elif S1 == "£":
                    Pound()
                elif S1 == "⁜":
                    TTTOrth()
                elif S1 == "※":
                    TTTDiag()
                elif S1 == "Bean":
                    Bean()
                elif S1 == "Double Bean":
                    Double_Bean()
                elif S1 == "Triple Bean":
                    Triple_Bean()
                elif S1 == ":c":
                    Sad()
                elif S1 == "▶trinagle":
                    Triangefunny()
                elif S1 == "■":
                    Square()
            if TrueArt == False:
                print(" ",S1)
            else:
                if S1 == "Cherry":
                    TrueCherry()
                elif S1 == "Double Cherry":
                    TrueDouble_Cherry()
                elif S1 == "Triple Cherry":
                    TrueTriple_Cherry()
                elif S1 == "Lemon":
                    TrueLemon()
                elif S1 == "Orange":
                    TrueOrange()
                elif S1 == "Apple":
                    TrueApple()
                elif S1 == "£":
                    TruePound()
                elif S1 == "⁜":
                    TrueTTTOrth()
                elif S1 == "※":
                    TrueTTTDiag()
                elif S1 == "Bean":
                    TrueBean()
                elif S1 == "Double Bean":
                    TrueDouble_Bean()
                elif S1 == "Triple Bean":
                    TrueTriple_Bean()
                elif S1 == ":c":
                    TrueSad()
                elif S1 == "▶trinagle":
                    TrueTriangefunny()
                elif S1 == "■":
                    TrueSquare()
            if FastMd == False:
                time.sleep(0.5)
            print("Slot 2 is:")
            if FastMd == False:
                if FastM == False:
                    time.sleep(1.5)
                else:
                    time.sleep(0.5)
            if ArtMode == False:
                print("")
            else:
                if S2 == "Cherry":
                    Cherry()
                elif S2 == "Double Cherry":
                    Double_Cherry()
                elif S2 == "Triple Cherry":
                    Triple_Cherry()
                elif S2 == "Lemon":
                    Lemon()
                elif S2 == "Orange":
                    Orange()
                elif S2 == "Apple":
                    Apple()
                elif S2 == "£":
                    Pound()
                elif S2 == "⁜":
                    TTTOrth()
                elif S2 == "※":
                    TTTDiag()
                elif S2 == "Bean":
                    Bean()
                elif S2 == "Double Bean":
                    Double_Bean()
                elif S2 == "Triple Bean":
                    Triple_Bean()
                elif S2 == ":c":
                    Sad()
                elif S2 == "▶trinagle":
                    Triangefunny()
                elif S2 == "■":
                    Square()
            if TrueArt == False:
                print(" ",S2)
            else:
                if S2 == "Cherry":
                    TrueCherry()
                elif S2 == "Double Cherry":
                    TrueDouble_Cherry()
                elif S2 == "Triple Cherry":
                    TrueTriple_Cherry()
                elif S2 == "Lemon":
                    TrueLemon()
                elif S2 == "Orange":
                    TrueOrange()
                elif S2 == "Apple":
                    TrueApple()
                elif S2 == "£":
                    TruePound()
                elif S2 == "⁜":
                    TrueTTTOrth()
                elif S2 == "※":
                    TrueTTTDiag()
                elif S2 == "Bean":
                    TrueBean()
                elif S2 == "Double Bean":
                    TrueDouble_Bean()
                elif S2 == "Triple Bean":
                    TrueTriple_Bean()
                elif S2 == ":c":
                    TrueSad()
                elif S2 == "▶trinagle":
                    TrueTriangefunny()
                elif S2 == "■":
                    TrueSquare()
            if FastMd == False:
                time.sleep(0.5)
            print("Slot 3 is:")
            if FastMd == False:
                if FastM == False:
                    time.sleep(1.5)
                else:
                    time.sleep(0.5)
            if ArtMode == False:
                print("")
            else:
                if S3 == "Cherry":
                    Cherry()
                elif S3 == "Double Cherry":
                    Double_Cherry()
                elif S3 == "Triple Cherry":
                    Triple_Cherry()
                elif S3 == "Lemon":
                    Lemon()
                elif S3 == "Orange":
                    Orange()
                elif S3 == "Apple":
                    Apple()
                elif S3 == "£":
                    Pound()
                elif S3 == "⁜":
                    TTTOrth()
                elif S3 == "※":
                    TTTDiag()
                elif S3 == "Bean":
                    Bean()
                elif S3 == "Double Bean":
                    Double_Bean()
                elif S3 == "Triple Bean":
                    Triple_Bean()
                elif S3 == ":c":
                    Sad()
                elif S3 == "▶trinagle":
                    Triangefunny()
                elif S3 == "■":
                    Square()
            if TrueArt == False:
                print(" ",S3)
            else:
                if S3 == "Cherry":
                    TrueCherry()
                elif S3 == "Double Cherry":
                    TrueDouble_Cherry()
                elif S3 == "Triple Cherry":
                    TrueTriple_Cherry()
                elif S3 == "Lemon":
                    TrueLemon()
                elif S3 == "Orange":
                    TrueOrange()
                elif S3 == "Apple":
                    TrueApple()
                elif S3 == "£":
                    TruePound()
                elif S3 == "⁜":
                    TrueTTTOrth()
                elif S3 == "※":
                    TrueTTTDiag()
                elif S3 == "Bean":
                    TrueBean()
                elif S3 == "Double Bean":
                    TrueDouble_Bean()
                elif S3 == "Triple Bean":
                    TrueTriple_Bean()
                elif S3 == ":c":
                    TrueSad()
                elif S3 == "▶trinagle":
                    TrueTriangefunny()
                elif S3 == "■":
                    TrueSquare()

            if FastMd == False:
                if FastM == False:
                    time.sleep(1.75)
                else:
                    time.sleep(1)
            else:
                time.sleep(0.25)
        else:
            print("\n",S1,end="          ")
            if FastM ==False:
                time.sleep(1)
            print(S2,end="          ")
            if FastM ==False:
                time.sleep(1)
            print(S3,"\n")
            if FastM ==False:
                time.sleep(1)
####################################################ROWEND(end of spin)#############################################
        if S1 == S2 and S2 == S3:
            if S1 == "Cherry":
                print("you gained 25 coins")
                Coins = Coins + 25
            elif S1 == "Double Cherry":
                print("you gained 50 coins")
                Coins = Coins + 50
            elif S1 == "Triple Cherry":
                print("you gained 75 coins")
                Coins = Coins + 75
            elif S1 == "Lemon":
                print("you gained 100 coins")
                Coins = Coins +100
            elif S1 == "Orange":
                print("you gained 100 coins")
                Coins = Coins +100
            elif S1 == "Apple":
                print("you gained 150 coins")
                Coins = Coins +150
            elif S1 =="£":
                print("you gained 100 coins")
                Coins = Coins+100
            elif S1 =="⁜":
                print("you gained 25 coins")
                Coins=Coins+25
            elif S1=="※":
                print("you gained 25 coins")
                Coins = Coins+25
            elif S1 == "Bean":
                print("you gained 50 coins")
                Coins = Coins +50
            elif S1 == "Double Bean":
                print("you gained 100 coins")
                Coins = Coins +100
            elif S1 == "Triple Bean":
                print("you gained 200 coins")
                Coins = Coins +200
            elif S1== "▶trinagle":
                print("▶you gained the trinagle jackpot▶ +1000 coins")
                Coins = Coins+1000
            elif S1 == ":c":
                print("you gained 2 coins :c")
                Coins=Coins +2
            elif S1 == "■":
                print("you gained 30 coins")
                Coins=Coins +30
            elif S1 =="█████████":
                print("███ gained █0 Coins")
        elif (S1 ==S2) or(S1==S3):
            if S1 == "Cherry":
                print("you gained 10 coins")
                Coins = Coins+10
            elif S1 == "Double Cherry":
                print("you gained 20 coins")
                Coins = Coins + 20
            elif S1 == "Triple Cherry":
                print("you gained 30 coins")
                Coins = Coins + 30
            elif S1=="Lemon":
                print("you gained 50 coins")
                Coins = Coins+50
            elif S1 =="Orange":
                print("you gained 50 coins")
                Coins=Coins+50
            elif S1 == "Apple":
                print("you gained 75 coins")
                Coins = Coins+75
            elif S1=="£":
                print("you gained 50 coins")
                Coins = Coins+50
            elif S1=="⁜":
                print("you gained 10 coins")
                Coins=Coins+10
            elif S1=="※":
                print("you gained 10 coins")
                Coins=Coins+10
            elif S1 == "Bean":
                print("you gained 25 coins")
                Coins = Coins+25
            elif S1=="Double Bean":
                print("you gained 50 coins")
                Coins = Coins +50
            elif S1=="Triple Bean":
                print("you gained 100 coins")
                Coins = Coins+100
            elif S1== "▶trinagle":
                print("you gained 100 coins")
                Coins = Coins+100                
            elif S1 == ":c":
                print("you gained 1 coin :c")
                Coins=Coins +1
            elif S1 == "■":
                print("you gained 15 coins")
                Coins=Coins +15
            elif S1 =="█████████":
                print("███ gained █0 Coins")
        elif(S2==S3):
            if S2 == "Cherry":
                print("you gained 10 coins")
                Coins = Coins+10
            elif S2 == "Double Cherry":
                print("you gained 20 coins")
                Coins = Coins + 20
            elif S2 == "Triple Cherry":
                print("you gained 30 coins")
                Coins = Coins + 30
            elif S2=="Lemon":
                print("you gained 50 coins")
                Coins = Coins+50
            elif S2 =="Orange":
                print("you gained 50 coins")
                Coins = Coins+50
            elif S2 == "Apple":
                print("you gained 75 coins")
                Coins = Coins+75
            elif S2 =="£":
                print("you gained 50 coins")
                Coins = Coins+50
            elif S2 =="⁜":
                print("you gained 10 coins")
                Coins = Coins+10
            elif S2 =="※":
                print("you gained 10 coins")
                Coins = Coins+10
            elif S2 == "Bean":
                print("you gained 25 coins")
                Coins = Coins+25
            elif S2=="Double Bean":
                print("you gained 50 coins")
                Coins = Coins +50
            elif S2=="Triple Bean":
                print("you gained 100 coins")
                Coins = Coins+100
            elif S2== "▶trinagle":
                print("you gained 100 coins")
                Coins = Coins+100
            elif S2 == ":c":
                print("you gained 1 coin :c")
                Coins=Coins +1
            elif S2 == "■":
                print("you gained 15 coins")
                Coins=Coins +15
            elif S2 =="█████████":
                print("███ gained █0 Coins")
        else:
            print("nothing came out :c")
        "--------------------------------Bonuses----------------------------------------"
        TripleCheck = TriStr
        if S1 == "Coin" or S2 == "Coin" or S3 == "Coin":
            print("Although...")
            if S1 == "Coin":
                print("Slot 1 was a Coin, +1 Coin")
                Coins = Coins+1
            if S2 == "Coin":
                print("Slot 2 was a Coin, +1 Coin")
                Coins = Coins+1
            if S3 == "Coin":
                print("Slot 3 was a Coin, +1 Coin")
                Coins = Coins+1
            if S1 == S2 and S2 == S3:
                print("since all 3 slots were Coin, +7 Coins and +3 Loyalty")
                Coins = Coins+1
                Loyalty = Loyalty+1
        if Loyalty >= 25:
            if (S1 =="⁜" and S2 =="※" and S3=="⁜") or (S1=="※" and S2 =="⁜" and S3 =="※" ):
                print("Although...")
                print("'※' and '⁜' bonus: +90 coins , + 3 Loyalty")
                Coins = Coins+90
                Loyalty = Loyalty+3
        if Hardmode  ==False:  
            if(S1=="Bean" and S2 =="Double Bean" and S3=="Triple Bean") or(S1=="Bean" and S2 =="Triple Bean" and S3=="Double Bean")or(S1=="Double Bean" and S2 =="Bean" and S3=="Triple Bean")or(S1=="Double Bean" and S2 =="Triple Bean" and S3=="Bean")or(S1== "Triple Bean"and S2 =="Bean" and S3=="Double Bean")or(S1== "Triple Bean"and S2 =="Double Bean" and S3=="Bean"):
                print("Although...")
                print("Bean,Double and Triple Bonus: +150 coins , + 1 Loyalty")
                Coins = Coins+150
                Loyalty = Loyalty+1
                TriStr = TriStr+1
            elif(S1=="Cherry" and S2 =="Double Cherry" and S3=="Triple Cherry") or(S1=="Cherry" and S2 =="Triple Cherry" and S3=="Double Cherry")or(S1=="Double Cherry" and S2 =="Cherry" and S3=="Triple Cherry")or(S1=="Double Cherry" and S2 =="Triple Cherry" and S3=="Cherry")or(S1== "Triple Cherry"and S2 =="Cherry" and S3=="Double Cherry")or(S1== "Triple Cherry"and S2 =="Double Cherry" and S3=="Cherry"):
                print("Although...")
                print("Cherry,Double and Triple Bonus: +75 coins, +2 Loyalty")
                Coins = Coins+75
                Loyalty = Loyalty+2
                TriStr = TriStr+1
        if GameMD == "William":
            if random.randint(1,100) != 100:
                TriStr = TriStr+1
        if TriStr > TripleCheck:
            time.sleep(0.5)
            if TriStr ==1:
                print("You feel lucky :)")
                time.sleep(0.5)
            elif TriStr == 2:
                print("you feel VERY lucky")
                time.sleep(1)
            elif TriStr == 3:
                print("you feel like if you have any more luck, something good might happen!")
                time.sleep(1.5)
            elif TriStr == 4:
                print("the machine seems to eject a load of coins, one hits you in the face, OW! -1HP   + 4096 Coins")
                Coins = Coins +4096
                WilliamHP = WilliamHP -1
                if InAp == False:
                    pressenter=input("press enter to resume\n>")
                else:
                    time.sleep(5)
            elif TriStr == 5:
                print("the machine's coin output explodes -50HP +1000001 Coins")
                Coins = Coins +1000001
                WilliamHP = WilliamHP -50
                pressenter=input("press enter to resume\n>")
                TriStr = 3
            if WilliamHP <= 0:
                Coins = -99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
                print("you died")
        else:
            TriStr=0
    "emergency measures"
    if Coins < 10 and Loyalty > 0:
        time.sleep(0.3)
        print("you have a low amount of coins, converting loyalty as backup")
        Coins = Coins + Loyalty
        print("converted",Loyalty,"loyalty to Coins")
        Loyalty = 0
        if InAp == True:
            InAp = False
            Ap = 0
            print("autoplay has been cancelled")
        time.sleep(0.2)

"------------------------------------------End of code----------------------------------------"
if Q == False:
    if Hardmode==False:
        print("you do not have enough coins to play as you had",Coins," ,:c")
    else:
        print("was it too hard?")
time.sleep(5)
Credits()
time.sleep(10)
print("so you do know you can restart the code right?")
time.sleep(5)
print("right?")
time.sleep(10)
if Q == False:
    print("I don't think you needed to stay this long, there is not a secret here")
if GameMD == "William":
    while True:
        print("█▀█  █▄█  ▀█▀")
        print("")
if Q == True:
    print("Your loyalty has been changed to health")
    Yhealth = Loyalty+25
    print("Your health is:",Yhealth)
    Bhealth = 10000
    print("the machine starts to shake")
    time.sleep(2)
    print("an evil █▀█  █▄█  ▀█▀ appears")
    time.sleep(1)
    "assign items"
    if pog == "True":
        nCli = 5
    if Loyalty >= 75:
        Ruler = 10
    print("you have engaged the █▀█  █▄█  ▀█▀ in combat")
    while Bhealth > 0:
        while VAction == False:
            if Yhealth <= 0:
                while True:
                    print("you got █▀█  █▄█  ▀█▀ted")
            Action = input("what will you do,\n enter 'O' for other inputs")
            Action = Action.upper()
            if Action == "O":
                print("actions are:\n ''RUN'' , ''Attack'' , ''Items'' , ''Stats''")
            if Action == "STATS":
                print("you are on",Yhealth,"health")
            if Action  == "RUN":
                print("you can█▀█  █▄█  ▀█▀ escape the █▀█  █▄█  ▀█▀")
            if Action == "ATTACK":
                while VAction == False:
                    print("your attack actions are:")
                    if Coins >= 10:
                        print("throw Coins")
                    if Loyalty >= 10:
                        print("Roll slots")
                    print("Punch")
                    print("Cancel")
                    Action = input("What will you do?")
                    Action = Action.upper()
                    if Action == "CANCEL":
                        VAction = True
                    elif Action == "PUNCH":
                        VAction = True
                    elif Action == "THROW COINS" and Coins >= 10:
                        VAction = True
                    elif Action == "ROLL SLOTS" and Loyalty >= 10:
                        VAction = True
                if Action == "CANCEL":
                    VAction = False
            if Action == "ITEMS":
                while VAction == False:
                    print("your items are:")
                    if nCli >= 1 :
                        print("clickbait","x",nCli)
                    if Ruler >=1:
                        print("roulette","x",Ruler)
                    print("cancel")
                    print("and nothing else")
                    Action = input("What will you do?")
                    Action = Action.upper()
                    if Action == "CANCEL":
                        VAction = True
                    elif Action == "CLICKBAIT" and nCli >= 1:
                        VAction = True
                        nCli = nCli -1
                    elif Action == "ROULETTE" and Ruler >= 1:
                        VAction = True
                        Ruler = Ruler -1
                if Action == "CANCEL":
                    VAction = False
                   
        "Actions"
        VAction = False
        if Action == "PUNCH":
            if random.randint(1,3) == 1:
                print("the █▀█  █▄█  ▀█▀ dodged")
            else:
                if random.randint(1,100) == 100:
                    print("CRITICAL HIT")
                print("the █▀█  █▄█  ▀█▀ took 1 damage")
                Bhealth = Bhealth-1
        if Action == "THROW COINS":
            if random.randint(1,5) == 1:
                print("the █▀█  █▄█  ▀█▀ dodged")
            else:
                if Coins <= 500:
                    print("throwing all your",Coins,"Coins")
                    ADmg = random.randint(1,Coins)
                else:
                    print("throwing 500 Coins")
                    ADmg = random.randint(1,500)
                print("the █▀█  █▄█  ▀█▀ got hit by",ADmg,"Coins , 2DMG per hit, -",ADmg,"Coins")
                Bhealth = Bhealth - 2*ADmg
                Coins = Coins - ADmg
        if Action == "ROLL SLOTS":
            print("rolling slots")
            print(sploosh[random.randint(0,Qsploosh)])
            S1=slots[random.randint(0,Qslots)]
            S2=slots[random.randint(0,Qslots)]
            S3=slots[random.randint(0,Qslots)]
            print(S1," ",S2," ",S3)
            if S1 == S2 and S2 == S3:
                print("CRITICAL HIT")
                print("the RNG meter exploded in the █▀█  █▄█  ▀█▀'s face, +100 Coins, 500DMG dealt")
                Bhealth = Bhealth - 500
                Coins = Coins + 100
            elif S1 == S2 or S1 == S3 or S2 == S3:
                print("the machine seems to eject a load of coins, 5 hit the █▀█  █▄█  ▀█▀'s face! + 33 Coins , 10 DMG dealt")
                Bhealth = Bhealth - 10
                Coins = Coins +33
        if Action == "CLICKBAIT":
            print("the █▀█  █▄█  ▀█▀ is busy watching the clickbait")
            print("FREEE DAMAGE 999 :O POGGGGGGGG!!!!!!!!!!!!!!!!!!!!!!! 'I jUST PLAYED THis Slot MAchinE aNd █▀█  █▄█  ▀█▀ toOk sOmE DamAge   ------>(999)' NOT CLICKBAIT OOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO :O POGGGGGG!!!!!!!!!!!! WOW")
            Bhealth = Bhealth - 999
        if Action == "ROULETTE":
            print("roulette spin for random 1 - 10 damage spam bonus:")
            roul=0
            for roulettespin in range(random.randint(10,20)):
                time.sleep(0.1)
                if roul==10:
                    roul=1
                else:
                    roul=roul+1
                print(roul,"damage")
                Bhealth = Bhealth - roul
            time.sleep(0.3)
            print("the roulette stopped on",roul,"bonus damage")
            Bhealth = Bhealth - roul
        "end of action"
        Action = ""
        "NUT ACTION"
        if Charge == False:
            NAction = random.randint(1,100)
        else:
            NAction = 100
            Charge = False
        if NAction >= Bhealth:
            print("The █▀█  █▄█  ▀█▀ uses █▀█  █▄█  ▀█▀ heal")
            NAction = random.randint(1,3)
            if NAction ==3:
                NAction = random.randint(0,10)
                print("The █▀█  █▄█  ▀█▀ healed",NAction,"health")
                Bhealth = Bhealth +NAction
            else:
                time.sleep(0.2)
                print("but it failed...")
        elif NAction <= 5:
            print("The █▀█  █▄█  ▀█▀ used █▀█  █▄█  ▀█▀ punch")
            if random.randint(1,5) == 1:
                print("you dodged")
            elif random.randint(1,5)==1:
                print("but it failed")
            elif random.randint(1,25) == 1:
                print(" the █▀█  █▄█  ▀█▀ punch exploded in the █▀█  █▄█  ▀█▀'s face")
                time.sleep(0.1)
                print("25 damage to the █▀█  █▄█  ▀█▀")
                Bhealth = Bhealth - 25
            else:
                if random.randint(1,25) == 25:
                    print("CRITICAL HIT")
                    time.sleep(0.1)
                    print("2 damage")
                    Yhealth = Yhealth - 2
                else:
                    print("it did 1 damage")
                    Yhealth = Yhealth - 1
        elif NAction <= 25:
            print("the █▀█  █▄█  ▀█▀ used █▀█  █▄█  ▀█▀ attack")
            if random.randint(1,5) == 1:
                print("you dodged")
            else:
                print("it did 3 damage")
                Yhealth = Yhealth - 3
        elif NAction <= 50:
            print("the █▀█  █▄█  ▀█▀  used █▀█  █▄█  ▀█▀  attack!")
            if random.randint(1,5) == 1:
                print("you dodged")
            else:
                if random.randint(1,3) == 1:
                    print("it did 3 damage")
                    Yhealth = Yhealth - 3
                else:
                    print("CRITICAL HIT!")
                    print("you took 5 damage!")
                    Yhealth = Yhealth - 5
        elif NAction <100:
            print("the █▀█  █▄█  ▀█▀ used █▀█  █▄█  ▀█▀ charge")
            print("the █▀█  █▄█  ▀█▀ is charging an attack")
            Charge = True
        elif NAction ==100 :
            print("the █▀█  █▄█  ▀█▀ used █▀█  █▄█  ▀█▀ beeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeem")
            if BP2 == False:
                print("but it failed")
            else:
                time.sleep(1)
                print("█▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ █▀█  █▄█  ▀█▀ ")
                time.sleep(1)
                print("the █▀█  █▄█  ▀█▀ beem did 21 damage !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
                Yhealth = Yhealth - 21
        NAction = 0
        if Bhealth <= 0 and BP2 == False:
            print("the █▀█  █▄█  ▀█▀ has died...")
            time.sleep(3)
            print("... the █▀█  █▄█  ▀█▀ came back to life, OH NOES")
            print("the nut must have used it's emergency loyalty exchange feature!!!")
            Bhealth = Bhealth + 25000
            BP2 = True
       
               
           
if BP2 == True:
    print("the █▀█  █▄█  ▀█▀ has died...")
    time.sleep(3)
    print("... the █▀█  █▄█  ▀█▀ dropped a nut on the floor")
    time.sleep(1)
    print("the end")
##############################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################
"############################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################"
##############################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################
"Update log"
#Forgot all of the times of updates before, sorry :/

"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~"
#############################################################July 2025#############################################################
"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~The Start of things to come Version~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~"
################################################################################################################################
"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~"
"02/07/2025"
"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~"
"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~The Starting Updates~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~"
"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~"
"MAJOR logging update +small balance update"
" 'exiting isn't it, an actual update log :), and hopefully, this will get extremely long, here is the progress I have made' "
">made an update log"
" ' oh and also for all of you cherry lovers (literally no one right now) a literal cherry reskin :/ (NO DON'T HURT ME I WAS BORED SO I DID THIS)"
">added an extra symbol,'■', to the pool of stuff"
#03/07/2025
#small balance update
#' made the clickbait bonus a little bit more engaging by actually telling you what to do to resume, stops eternal stuck, and improved square(i sorta didn't want square to be bad anymore)'
#> made (was) line 122, the clickbait input line state 'press [ENTER] to continue' to actually tell you what to do
#>'■' now gives 30 on a triple instead of 25, and 15 on double instead of 10
#'QOL IMPROVEMENT :)
#> added a new imput "O", for other options and edited the input line to include it
"08/07/2025"
"small comment update"
"'Apologies about lack of updates, my 0 current fans(as if that will ever grow :/), I have just been sick on friday, and had a cold on monday,it is tuesday rn, today we do not really have much in the ways of updates'"
"'...'"
"'i guess we have a bit, but not much'"                                                                                   #haha funni joke bit as in storage hahahahahahaha(sarcasm)
"'that was a hint, I suppose'"
"> made some comments, and made some comments more comedic"
#09/07/2025
#small comment update
#'lemme just make a few adjustments, I will try to actually make SOME CONTENT not just lazy comments starting tomorrow(if I remember)'
#>added more comdic comments/made some more comedic
#>changed clickbait message a LittLe bIt,(Charlie's idea)[literally just changed some CApS to nONcaPs/vice versa]
#>deleted the RIDICULOUS amount of                                                            space that is before the '#Play' and '#Quit' comments
"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~"
"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~The Alternate Update~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~"
"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~"
" 'this is our first proper update (exculding the 1st one), these will be less common than the ones you are currently used to, and take over multiple days :o(yet again, excluding the 1st one)' "
" >>> 10/07/2025"
" 'here is an alternate version for bonuses :) it makes them SOLD'"
" >added alternate bonus feature (ALB to use,or just O to see if you forgot)"
" >made updates look fancy"
" >added a slightly broken loyalty exchange feature to use, press [L], then [X] then [ENTER], when on the choices menu(WILL FIX BEFORE FULL UPDATE!)"
" >>> 11/07/2025"
" 'n o' "
" >>> 14/07/2025"
" ' on friday I had a useless speech assessment, and i needed stress relief and played this instead of doing the usual updates' "
" ' oh yeah cherry is broken with loyalty exchange and so I nerfed it'"
" >Cherry now gives 5 coins on a double, instead of 10, maintains the 25 on triple, however"
" >>>15/07/2025"
" 'I think that will be all for until past the summer holidays, and all for the Alternate Update, thank you all (literally no one :c for joining us for this update, and I hope to make another large one soon, that is all for now '"
" 'Have a nice day'"
" > added a little 'Have a nice day' message if you quit"
#16/07/2025
#goodbyes to year 10
#' goodbye year 10, it was nice knowing you.'
#>added a 10 bonus, to commemerate year 10, the starting year of this project, the 10 chances bonus
#'THAT IS ALL FOR NOW, UPDATES SHALL COMMENCE ONCE YEAR 11 STARTS'
"17/07/2025"
" 'don't ask, i'm just bored so i made more Customisation♥, oh and sleep deprived "
" 'what did i do ^^^ !!!, and it's '' i'm sleep deprived'' actually '"
" >added the disable feature for one line and also for fast mode"
" > added a ''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''polite'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''' notice to enter an integer on the amount of coins, try it out if you want"
#3/09/2025
#It is now year 11
#'time for a little celeration to celebrate my last year in scool :)'
#>added the chance for a 10 chances bonus to trigger an 11th bonus
#'no clue if it works but good luck"
"04/09/2025"
"minor patches/QoL update"
">fixed the error making loyalty bonuses(and also the messages) to spam if you use loyatly exchange on the specific loyaty amounts"
">fixed the error making entering a non integer crash"
">made a loading progress"
">started work on splash texts"
#05/09/2025
#minor QoL update
#>Finished splash texts
#> added a new command 'S' to display a random splash text
"08/09/2025"
"Roulette bonus update"
"but first off:"
">fixed a LX bug causing not using LX to still give 3 coins, but only when no messages were displayed"
">added roulette bonus"
#09/09/2025
#>added more splash texts
"---------------------------------------------------------------------------------------------"
"-----------------------------------The Art And More Update-------------------------------------"
"---------------------------------------------------------------------------------------------"
"10/09/2025"
">added Double/Triple Cherry, same rules as bean"
"> made luck have a timing thingy sortof"
#11-12/09/2025
#>added credits
#>added hardmode
"16/09/2025"
">added loading texts"
#17/09/2025 - 29/09/25
#>art has been added
"30/09/2025"
">made comments look nice"
">added more art"
#31/09/2025 - 6/09/2025
#>made some fun/debug admin options
"---------------------------------------------------------------------------------------------"
#---------------------------------------------------------------------------------------------#
#----------------------------The Loyalty2ElectricBoogaloo Update------------------------------#
#-----------------------------------16/11/2025-05/12/2025-------------------------------------#
#                   Dev message                   #
"Hello everyone, and here we are again, a FULL NEW UPDATE this time ACTUALLY STRAIGHT AFTER :) this means I am actually regaining the motivavion to continue"
"this update comes with overhauling(sort of) the Loyalty system"
#                   New Content                   #
">added the loyalty backup exchange"
">added loyalty verification(the LUpgrade)"
">added a read me message at the start"
">as there are more ways of gaining loyalty, some bonuses have bonus parts that require enough loyalty to obtain"
">added Coin to the slots reel"
">Added a cosmetic nut on the floor of the machine"
#                   Balancing                   #
"         Buffs         "
">made most bonuses give loyalty as an extra bonus"
">Cherry has now reverted to 10 Coins in a double, changed Double Cherry and Triple Cherry accordingly"
"         Nerfs         "
">nerfed the overpowered loyalty exchange system, now reduces cost by 2 instead of 3"
">nerfed the trinagle double bonus, has to gave at least 100 Loyalty to trigger (otherwise it just replaces 1)"
#                   Non Balancing Changes                   #
">renamed the 'admin' variables/texts to Gamemode, as it suits it more well"
">updates will now look like this update, patches will be in full red the green line is used to start an update(old updates retain their old style)"
">changed the timer for credits from 10 seconds to 5 seconds"
"---------------------------------------------------------------------------------------------"
#09/12/2025-12/12/2025                   Minor Patch
"Fixed some wierd issues"
">fixed an aethetic nut not correctly dropping suitable bonus text"
">fixed ※ on a Slot 1 and Slot 2 double awarding 25 instead of 10"
"Also finally finished a thing"
"> finished the read me message, complete with tips"
">fixed bug making 1 line mode say slot 1 is"
"---------------------------------------------------------------------------------------------"
#---------------------------------------------------------------------------------------------#
#-------------------------------------The Guidance Update------------------------------------#
#-----------------------------------12/12/2025-18/12/2025-------------------------------------#
#                   Dev message                   #
"I know it may seem a bit much with so many updates at once, but i had a spark of inspiration to update the game again"
"this will hopefully help out new players more"
"so basically because it is so tiring to make that is basically it"
#                   New Content                   #
">Added the guide, and guide pages"
"---------------------------------------------------------------------------------------------"
#19/12/2025                   Bug fix + Qol
"Fixed an issue"
">fixed 'INPUTS' not working on guide"
"Changed some text to improve the experiance"
">Changed OL to say disable with DOL in the guide"
">The guidance update now has end date 18/12/2025, was 18/12/0000"
">fixed missing entries on credits"
"I just keep telling myself 'School will finish soon, stop updating at school or you will lose your progress, but it's just too tempting to '''''improve''''' the project"
"---------------------------------------------------------------------------------------------"
#---------------------------------------------------------------------------------------------#
#--------------------------------The Configuration Station Update-------------------------------#
#-----------------------------------06/02/2026-09/02/2026-------------------------------------#
#                   Dev message                   #
"I know that it has been one month since the last update, but I was focused on my card game attempt to vary my coding experience"
#                   New Content                   #
">added configuration so that loading can be faster"
