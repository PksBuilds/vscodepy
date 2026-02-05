class solution:
    def __init__(self):
       self.balance=1000

    def bank_acc(self):
      
      k=input("enter your name:")
      
      bank_type=str(input("enter A or B:")).upper()
      amount=float(input("enter amount:"))
      if bank_type=="A":
        print("debit acc")
        if amount<=self.balance:
           self.balance-=amount
           print("amount debited")
        elif amount>=self.balance:
           print("insuff balance")
           
        

      elif bank_type=="B":
         print("credit acc")
         self.balance+=amount
         print("amount credited")
      else:
         print("invalid input")

      
      print("your balance is:", self.balance)
      

      
if __name__ == "__main__":
    sol=solution()
    sol.bank_acc()
    sol.bank_acc()
    