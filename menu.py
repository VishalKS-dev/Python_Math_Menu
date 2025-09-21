import os
os.system("cls")
from perfect import perfect
from strong import strong
from arms import arms
from fibo import fibo

# init --> No need to put style.reset_all.only valid in Apply Fore colour.

from colorama import Fore,Back,Style,init
init(autoreset=True)

# pyfiglet --> Figlet --> to design a Title Like Main menu....etc...
# install --> pip install pyfiglet
 
from pyfiglet import Figlet
f = Figlet(font="slant")

import time
time.sleep(0)


L = True
while L:
    os.system("cls")
    ascii_art = f.renderText("Main Menu")
    ascii_lines = ascii_art.splitlines()
    for line in ascii_lines:
        print(Fore.CYAN + line.center(115))
    print()
    print(f"{Fore.YELLOW}       1. Perfect Number or Not ".center(115))
    print("\n")
    print(f"{Fore.YELLOW}       2. Strong Number or Not  ".center(115))
    print("\n")
    print(f"{Fore.YELLOW}       3. Armstrong Number      ".center(115))
    print("\n")
    print(f"{Fore.YELLOW}       4. Fibonacci Series      ".center(115))
    print("\n")
    print(f"{Fore.YELLOW}       5. Exit                  ".center(115))
    print("\n")             
    A = input(f"{Fore.MAGENTA + Style.BRIGHT}       Enter the Choice (1 to 5) --> : {Style.RESET_ALL}".center(115).rstrip()).rstrip()
    if(A == '5'):
        L = False
    elif A == '1' :
        perfect()
    elif A == '2' :
        strong()
    elif A == '3':
        arms()
    elif A == '4':
        fibo()
    else :
        print("\n")
        print(f"{Fore.RED + Style.BRIGHT}Invalid Choice ! Please Enter the Choice (1 to 5) ...{Style.RESET_ALL}".center(120))
        input()




            
        