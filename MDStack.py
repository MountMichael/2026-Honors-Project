Stack = ["0-WVMD Border","3.4-Weverton Lot", "14-Turners Gap Lot","1.7-Washington Mounument State Park","3.2-I70 Lot","15.5-High Rock Lot"
            ,"2.9-Pen Mar Park","0.2-MDPA Border"]

MD_Len = len(Stack)


##MD_Stack.append("0.2-WVMD Border") - How to add seperatley to stacks
def Test_Print():
    print(Stack)
    print(MD_Len)
    
def MD_Sumary():    
    print("MD has a total of:", MD_Len, "availible lots on the AT. The respective lots are:")
    for i in range ((MD_Len)):
        print (i+1,MD_Stack[i])
    #print("The total distance of the AT in MD is roughly:") - Test Value
    result = Stack[0].split("-")
    #print(result) - Test Value
    MDist_Stack = []
    MDName_Stack = []
    for i in range ((MD_Len)):
        result = Stack[i].split("-")
        MDist_Stack.append(float(result[0]))
        MDName_Stack.append(result[1])
    #print(MDist_Stack,MDName_Stack)- Test Value
    MD_Sum = 0
    for i in range ((MD_Len)):
        MD_Sum += MDist_Stack[i]
    print("There are", round(MD_Sum, 2), "total trail miles in MD")

    



##Questions
#How to save stack better?
#How to make it last?

#What should write up look like?
##Observations
#I should start thinking about making a main soon, but I have a good operation going so far

