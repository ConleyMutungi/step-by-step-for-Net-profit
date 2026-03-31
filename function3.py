# How functions communicate
# functions communicate with each other for proper functionality the same way the same way people in a business have different roles but help each other
def salary():
    gross = 2000000 # Gross income value 2000000 obtained is assigned to gross
    return  gross  # The value 2000000 is exposed as a function
    stuff = 50000

def tax(): # Creating a function that is defined as tax
    return salary()* 0.3 # The value 0.3 is exposed as a function...Therefore this is where tax is calculated from. 
print(tax()) # tax is written out


# If you want a function to share a value we use return
# You can only have one return in the function. This is because a return marks the end of a function so otheer proceeding values will be ignored.


# Write down steps with each step with a statement (with code examples) that you can use to create functions that can show someone's net pay after tax
def net(): # Defining the function net 
    print(salary() - tax()) # Net Profit is calculated from this step whereby the tax is subtracted from the original salary
print(net()) # Net salary is printed out    