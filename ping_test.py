#!/usr/bin/env python3
#Ping Test Script for Assignment 1
#Philip Rubbo III

#Imports
import subprocess
import os

#Callable Variables
RIT_DNS = "129.21.3.17"
GOOGLE_URL = "www.google.com"

#gets gateway
def find_gateway():
    #dynamically gets gateway output
    output = subprocess.run(["ip", "r"], capture_output=True, text=True)

    #parses output for address
    for line in output.stdout.split("\n"):
        if line.startswith("default"):
            return line.split()[2]

    #if unable to find
    return "Unable To Be Found"
os.system("clear")

while True:
    #Presents Ussers with Menu Options
    print("Ping Test Menu Options!")
    print("1. Display Default Gateway")
    print("2. Test Local Connectivity")
    print("3. Test Remote Connectivity")
    print("4. Test DNS Resoltuion")
    print("5. Exit/Quit Ping Test")
    
    selected_option = input("\nSelect Option (Type Number 1-5): ")

    #Fetches Getway Dynamically
    if selected_option == "1":
        dynamic_gateway = find_gateway()
        print("\nDefault Gateway is", dynamic_gateway)


    #Pings Gateway to Test Local Connectivity
    elif selected_option == "2":
        dynamic_gateway = find_gateway()

        print("\nTesting Local Connectivity")

        result = subprocess.run(["ping", "-c", "1", dynamic_gateway], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        if result.returncode == 0:
            print("Gateway has been reached")
        else:
            print("Gateway is not reachable")

    #pings RIT_DNS to test Remote Connectivity
    elif selected_option == "3":
        print("\nTesting Remote Connectivity")
        subprocess.run(["ping", "-c", "4", RIT_DNS])

    #pings google URL to test DNS Resolution
    elif selected_option == "4":
        print("\nTesting DNS Resolution")
        subprocess.run(["ping", "-c", "4", GOOGLE_URL])

    #exits the script
    elif selected_option == "5":
        print("\nExiting script")
        break

    #if choice is improperly entered
    else:
        print("\nInvalid Choice, Please Select a Number (Type 1 to 5)")
    
    #Enter prompt to break apart while loop commands
    input("\nPress Enter To Continue")
    
    #Clears screen when script loops
    os.system("clear")

