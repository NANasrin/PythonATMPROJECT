#ATMProject.py<--------- File Name and Module Name
from ATMExcept import DepositError,WithDrawError,InSuffFundError
from ATMMenu import menu
from ATMOperations import deposit,withdraw,balenq
import getpass
def atm():
    while(True):
        menu()
        try:
            ch=int(input("Enter UR Choice:"))
            match(ch):
                case 1:
                    try:
                        deposit()
                    except ValueError:
                        print("\tDon't try to deposit alnums,strs,symbols")
                    except DepositError:
                        print("\t Don't Enter -ve and Zero as Deposit Amount:")
                case 2:
                    try:
                        withdraw()
                    except ValueError:
                        print("\t Don't try to with draw alnums ,strs,symbols")
                    except WithDrawError:
                        print("\t Don't Enter -ve and Zero as Deposit Amount:")
                case 3:
                    balenq()
                case 4:
                    print("thx for this project")
                    break
                case _:
                        print("\tUR Selection of Operations is wrong--try again")
        except ValueError:
            print("\t \tDon't try to deposit alnums,strs,symbols")
#main program
pwd=getpass.getpass(prompt="Enter UR Password")
if(pwd=="Shaik"):
    atm()
else:
    print("Invalid User --- Try Again")





