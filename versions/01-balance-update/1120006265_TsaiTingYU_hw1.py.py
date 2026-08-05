#!/usr/bin/env python
# coding: utf-8

# In[9]:


initial_balance = float(input("How much money do you have? ")) #may or may not be in debt
transaction = input("expense or income? ")

if initial_balance != float(): #recording intial balance
        print("invalid input")
  
if transaction == "expense": #see whether its income or expense
    expense_data = input()
    expense_list = expense_data.split()
    expense = abs(float(expense_list[-1])) #prevent operand misunderstanding due to user input and taking last item in list since expect user to specify amoubt last
    new_balance = float(initial_balance - expense)
elif transaction == "income" :
    income_data = input()
    income_list = income_data.split()
    income = abs(float(income_list[-1]))
    new_balance = float(initial_balance + income) 

print("Your new balanceis %f" %new_balance)    #inserting calculated balance after transaction



# In[ ]:





# In[ ]:





# In[ ]:




