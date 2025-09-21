from colorama import Fore,Back,Style,init
init(autoreset=True)

def fibo():
    import os
    os.system("cls")
    L1 = True 
    while(L1):
        os.system("cls")
        f1 = 0            
        f2 = 1
        print("\n")
        Numbers = int(input(f'{Fore.YELLOW}How many numbers we need to find fibonacci series ? :{Style.RESET_ALL}'))
        print("\n")
        print(f1)
        print("\n")
        if Numbers > 1:
            print("\n")
            print(f2)
            print("\n")
        for i in range(3,Numbers + 1):
            f = f1 + f2
            print("\n")
            print(f)
            print("\n")
            f1 = f2
            f2 = f
        input(f"{Fore.GREEN}Press Enter Key...")
        print("\n")
        N = input(f"{Fore.CYAN + Style.BRIGHT}Do you want to continue {Fore.GREEN}y/n : {Style.RESET_ALL}").lower().rstrip()
        if(N == 'y'):
            L1 = True
        else :
            print("\n")
            input(f"{Fore.GREEN}Press Enter Key to Return the Main Menu...")
            L1 = False
    

