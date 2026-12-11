head = ("WELCOME TO PYTHON BANK")
print(head)
head2 = 1000

print ("1. check balance")
print("2. deposit money")
print("3.withdrawal amount")
print("4.loan")
print("5.creditcard")
print("6. calculate profit or loss ")
print("7. exit ")
option = int(input("which option are you picking:"))
def addbalance(checkbalance, head2):
        return checkbalance + head2
if option == 1:
    print(f"current balance $: {head2}")

elif option == 2:
    depositamount = int(input("enterdepositamount:"))
    if depositamount > 0:
    
     head2 = addbalance(depositamount, head2)
     print("deposit succesfull")
     print(f"deposit : {head2}")
    else:
        print("invalid amount")

elif option == 3:
    def substractbalance(head2, withdrawalamount):
      return head2 - withdrawalamount
    withdrawmoney = int(input("withdrawal:"))
    if withdrawmoney == 0 or (withdrawmoney < 1):
        print("invalid amount")
    elif withdrawmoney <= head2:
     head2 = substractbalance(head2, withdrawmoney)
     print("withdraw successful")
     print (f"balance : {head2}")
    else : 
        print("insufficient funds")


elif option ==4:
 def loan(age, annualincome, creditscore):
     return age>= 18 and annualincome >= 30000 and creditscore >= 650
# grant = int(input("how much do you need:"))
 age = int(input("age:"))
 annualincome = int(input("annualincome:"))
 creditscore = int(input("creditscore:"))
 eligible  = loan( age, annualincome, creditscore)
 if eligible:
     print("loan approved")
 else :
    print('loan denied')

elif option == 5:
 def creditcard(age, annualincome, creditscore):
     return age >= 18 and (annualincome >= 40000 or creditscore >= 700)
 age = int(input("age:"))
 annualincome = int(input ("annualincome:"))
 creditscore = int(input("creditscore:"))
 give = creditcard(age, annualincome, creditscore)
 if give:
     print("creditcard approved")
 else :
     print("creditcard denied")   
    
elif option == 6:
    def substract(income, expenses):
        return income - expenses

    income = int(input("income:"))
    expenses = int(input("expenses:"))
    total = substract(income, expenses)

    if total > 0:
        print(f"profit: {total}")
    elif total == 0:
        print("break even")
    elif total < 0:
        print(f"loss: {abs(total)}")

elif option == 7 :
    
 print("thank you for using python")
else :
   print("invalid option")
    
