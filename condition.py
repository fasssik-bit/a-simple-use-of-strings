#Excersie for the stirngs
Username = input("enter your user name :")

if len(Username) > 12:
 print("Please Choose Username Under 12 Chracters")
elif not Username.find(" ") == -1:
   print("your username doesn't contain any spaces")
elif not Username.isalpha():
   print("your username contain digits")
#elif not Username.isalpha():
    #print("your username should contain only letters (no digits or symbols)")
else :
    print(f"Welcome {Username} ")
