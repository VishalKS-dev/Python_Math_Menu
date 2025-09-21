from colorama import Fore,Style,init
import start_end 
init(autoreset=True)


def perfect():
    import os
    os.system("cls")
    L1 = True 
    while(L1):
        os.system("cls")
        print("\n")
        Start, End = start_end.start_end()
        A = Start
        found = False
        while (A <= End) :
            div = 1
            Sum = 0
            while (div < A):
                if A % div == 0 :
                    Sum += div
                div += 1             
            if(A == Sum):
                print("\n")
                print(f"{A}",end =" ")
                found = True
            A += 1
        if not found :
            print("\n")
            print(f"{Fore.RED + Style.BRIGHT}Perfect Numbers Not Found in b/w these Numbers...{Style.RESET_ALL}")
        print("\n")
        N = input(f"{Fore.CYAN + Style.BRIGHT}Do you want to continue {Fore.GREEN}y/n : {Style.RESET_ALL}").lower().rstrip()
        if(N == 'y'):
            L1 = True
        else :
            print("\n")
            input(f"{Fore.GREEN}Press Enter Key to Return the Main Menu...")
            L1 = False



