# Heading Menu Style Coding

import os
os.system("cls")
from colorama import Fore,Style,init
init(autoreset=True)
from pyfiglet import Figlet
f = Figlet(font="slant")

Loop = True
while Loop:
    a = f.renderText("      Hello Vishal")
    # b = a.splitlines()
    # for i in b:
    print(Fore.GREEN + a.center(115))
    i1 = input("y_n")
    if i1 == "y":
        Loop = True
    else :
        Loop = False