#ATMOperations.py<--------File Name and Module Name
from ATMExcept import DepositError,WithDrawError,InSuffFundError
bal=500.00 #Global Variable
def deposit():
    damt=float(input("Enter U r Deposit Amount :"))#there is possibilty of raiasing Value Errors
    if (damt<=0):
        raise DepositError
    else:
        global bal
        bal=bal+damt
        print("\t u r Account xxxxxxxx123 Credicted with INR:{}".format(damt))
        print("\t Now U r Account xxxxxxxx123 Balence after Deposit InR:{}".format(bal))
def withdraw():
            global bal
            wamt=float(input("Enter UR Withdraw Amount:"))## there is Possibility of Raiaising Value Error
            if(wamt<=0):
                raise WithDrawError
            elif((wamt+500)>bal):
                raise InSuffFundError
            else:
                bal=bal-wamt
                print("\t U r Account xxxxxxxx123 Debited with INR:{}".format(wamt))
                print("\t Now Ur Account xxxxxxxx123 Balence After withdraw INR:{}".format(bal))
def balenq():
    print("\t U r Account xxxxxxxx123 Balence INR:{}".format(bal))
