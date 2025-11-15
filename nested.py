medical_condition=input("Do you have any medical conditions? (yes/no)")
if medical_condition=="yes" or medical_condition=="Yes" :
    print("You are allowed to take the exam.")
else: 
    attendance=int(input("Enter your attendance: "))
    if attendance>=75 :
        print("You are allowed to take the exam. ")
    else: 
        print("You are not allowed to take the exam.")