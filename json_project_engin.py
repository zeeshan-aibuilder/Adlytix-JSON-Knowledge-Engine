#--------------------------------------------------------------------
#                  Json Creation and Implementation
#--------------------------------------------------------------------
#********************************************************************
#====================================================================
#                   Eid Day But No Time to Waste
#====================================================================

import time
import json

def Dhondo():

    with open("knowledge.json", "r") as j_file:
        data = json.load(j_file)
            
    while True:
        
        question = input("Ask Your Question = ")
        if question.lower() == "e":
            print("Jazak Allah!\nTake Care Of Your self\nAllah Hafiz🥰")
            break

        que = question.lower().split()    
        found = False
        
        for group in data:
                for pin in que:

                    if pin in group["keywords"]:
                        print("------------------------------------------------------------")
                        print(group["answer"])
                        print("------------------------------------------------------------\n")
                        print("Enter E to Exit Q/A Section")
                        found = True
                        break

                if found:
                    break

        if not found:
            print("I'm Sorry My Brain Is Under Developement!\nPlease Contact With M Zeeshan At 03710712972")
            


def machine():
    while True:
        print("^====================================================================^")
        print("            M Zeeshan Bot Creation Using Json File")
        print("^====================================================================^")
        time.sleep(1)
        print("\n")

        print("Enter 1 To Ask Question")
        print("Enter e To Exit")
        time.sleep(0.5)
        
        no = input("Enter Your choice = ")

        if no == "1":
            print("====================================================================")
            print("﷽")
            time.sleep(1)
            Dhondo()

        elif no.lower() == "e":
            print("====================================================================")
            print("جزاك الله خير")
            time.sleep(1)
            print("Thank You For Working with Us So ")
            time.sleep(0.2)
            print("You Should Take A Rest")
            time.sleep(1)
            print("Allah Hafiz 🥰")
            time.sleep(1)
            break


machine()