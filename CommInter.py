Inventory = []
CommList = ["Additem","Removeitem","Exit","Viewinventory"] #array of valid commands
NoInvent = ["Empty","Blank","N/a"] #item names that are invalid and will be changed if they are attempted to be added to inventory




print("Command Interface test")

while True:
    UserChoi = input("Please enter a command").capitalize() #whatever is input is capitalized for the sake of organization
    if UserChoi not in CommList: #should only use valid commands from the command list array
        print("Invalid Command, please use the following: ")
        for i in CommList:
            print(i)
        continue    
    else:
        if UserChoi == CommList[2]:  #Exit command
            break
        if UserChoi == CommList[3]: #Viewinventory command
            print("Current Inventory: ")
            for i in Inventory:
                print(i)
            continue
        if UserChoi == CommList[0]: #Additem command
            ItemAppend = input("Which item?").capitalize()
            if ItemAppend in NoInvent: #changing invalid item names
                ItemAppend = "BlankItem"
                Inventory.append(ItemAppend)
            Inventory.append(ItemAppend)
            print("Item added to inventory! use 'Viewinventory' to view the current inventory")
            continue
        if UserChoi == CommList[1]: #Removeitem command
            Itemremove = input("which item?").capitalize()
            if Itemremove not in Inventory: #if an item isnt in the inventory, go onto the next iteration of the loop.
                print(Itemremove+" not in inventory")
                continue
            else:
                Inventory.remove(Itemremove)
                print(Itemremove+" has been removed from inventory!")
                continue