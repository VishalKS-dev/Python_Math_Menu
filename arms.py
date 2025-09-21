from colorama import Fore,Back,Style
from start_end import start_end

def arms():
    import os
    os.system("cls")
    L1 = True
    while(L1):
        os.system("cls")
        print("\n")
        Start, End = start_end()
        found = False
        for A in range(Start,End + 1):
            PD = len(str(A))
            # print(PD)
            # input() 
            No1 = A
            Sum = 0
            while(No1 != 0):
                R = No1 % 10 
                P = R ** PD
                Sum += P
                No1 //= 10
            if (A == Sum):
                print("\n")
                print(f"{A}",end =" ")
                found = True
        if not found :
                print("\n")
                print(f"{Fore.RED + Style.BRIGHT}Armstrong Numbers Not Found in b/w these Numbers...{Style.RESET_ALL}")
        print()
        print("\n")
        N = input(f"{Fore.CYAN + Style.BRIGHT}Do you want to continue {Fore.GREEN}y/n : {Style.RESET_ALL}").lower().rstrip()
        if(N == 'y'):
            L1 = True
        else :
            print("\n")
            input(f"{Fore.GREEN}Press Enter Key to Return the Main Menu...")
            L1 = False