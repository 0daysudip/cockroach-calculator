Company_Name = input("Search Desired Company's Name: ")
Job_Position = input("Search The Desired Job Position: ")
Company_Level = int(input("Enter Your Company's Level by Goverment: "))
New_Job_Offer = "Hey Tech Folks, Look New Job Offer !!!  "

if Company_Level > 7:
    print (New_Job_Offer * Company_Level)
elif Company_Level < 7:
    print("New Job Offer !!! Check it out !!!" * Company_Level)
else :
    print("Search Again For Job You Nerd.")

