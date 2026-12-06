########################################################
# Task A9_T2
# Developer : Israt Jahan Priya
# Date 2026-12-06
########################################################

import sys

def main():
    print("Program starting.")
    code = int(input("Insert exit code(0-255): "))
    if code == 0:
        print("Clean exit")
    else:
        print("Error code")
    sys.exit(code)

main()