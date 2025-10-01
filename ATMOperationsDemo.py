#ATMOperationsDemo.py<----main Program
from ATMExcept import DepositError,WithDrawError,InSuffFundError
from ATMMenu import menu
from ATMOperations import deposit,withdraw,balenq
while(True):
    menu()
    try:
        ch=int(input("Enter UR choice:"))
        match(ch):
            case 1:
                try:
                    deposit()
                except ValueError:
                    print("\t Don't try to Deposit alnums,strs,symbols")
                except DepositError:
                    print("\t Don't Enter -ve and Zero as Deposite Amount:")
            case 2 :
                try:
                    withdraw()
                except ValueError:
                    print("\t Don't Try to Withdraw alnums, strs,symbols:")
                except WithDrawError:
                    print("\t UR Account does Not Contain sufffunds--read python notes ")
            case 3:
                balenq()
            case 4:
                print("thx for this project")
                break
            case _:
                print("\t Ur selection pf Operation is Wrong Try Again")
    except ValueError:
        print("\tDon't enter alnums,strs and Symbols ---Try again")


