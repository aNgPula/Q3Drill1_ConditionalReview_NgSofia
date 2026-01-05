from pyscript import document, display

def Login(e):
    Password = document.getElementById("Password").value #To get the inputed password that the user inserted.

    if Password == 'PRESENT': #If the user inputed PRESENT in the input then the code block associated with this condition will be executed.
        CMessage = "Password is correct. Yipee!" #This is the message that will be executed if the user putsP PRESENT in the input, indicating that they sucessfully entered the password.

    elif Password == "": #This condition will trigger if the user left the input blank, sending a message that they need to enter a password.
        CMessage = "Enter a password." #This is the message triggered if the user left the space blank.

    else: #If the user inputed anything else but PRESENT, then this condition will trigger. This condition will cause a message to pop up, indicating to the suer that their password was wrong.
        CMessage = "Password is incorrect. Try again!" #This is the message triggered if the user inputted the wrong password.

    display(CMessage, target="ConfirmationMessage") #Depending on the password the user inputted, the message will pop up via the variable "CMessage" shown through the id "ConfirmationMessage". This is to show the user whether they got the correct password, they put in the wrong password, or they left the password input blank.
   
"""
References:
aNgPula. (n.d.). Angpula/Fv_ict9ruby_q4project_ng. GitHub. https://github.com/aNgPula/FV_ICT9Ruby_Q4Project_Ng 
Warfield, D. (2021, September 22). How to use a variable from another function in python 3?. Stack Overflow. https://stackoverflow.com/questions/69288461/how-to-use-a-variable-from-another-function-in-python-3 
"""