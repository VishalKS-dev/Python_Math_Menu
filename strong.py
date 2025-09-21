import start_end
from colorama import Fore,Style,Back,init
init(autoreset=True)



def strong():
    import os
    os.system("cls")
    L1 = True
    while (L1):
        os.system("cls")
        print("\n")
        Start, End = start_end.start_end()
        A = Start
        found = False
        while (A <= End):
            No1 = A
            Sum = 0
            while(No1 != 0):
                R = No1 % 10 
                F = 1
                for i in range(1,R+1):
                    F *= i
                # print(Sum)
                Sum += F
                No1 //= 10
            if (A == Sum):
                print("\n")
                print(f"{A}",end =" ")
                found = True
            A += 1

        if not found :
            print("\n")
            print(f"{Fore.RED + Style.BRIGHT}Strong Numbers Not Found in b/w these Numbers...{Style.RESET_ALL}")
        print("\n")
        N = input(f"{Fore.CYAN + Style.BRIGHT}Do you want to continue {Fore.GREEN}y/n : {Style.RESET_ALL}").lower().rstrip()
        if(N == 'y'):
            L1 = True
        else :
            print("\n")
            input(f"{Fore.GREEN}Press Enter Key to Return the Main Menu...")
            L1 = False

