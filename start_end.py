from colorama import Fore,Style


def start_end():
    Start = int(input(f"{Fore.YELLOW}Enter a Starting Number :{Style.RESET_ALL}"))
    print("\n")
    End = int(input(f"{Fore.YELLOW}Enter the Ending Number :{Style.RESET_ALL}"))
    return Start,End