items = []

categories = []

quantities =[]

print("...............Welcome to the Inventory List Analyzer...............")
print("")
while True:
   
    
    item = input("Enter item name: ")
    category = input("Enter category: ").lower()
    quantity = int(input("Enter quantity: "))

    items.append(item)
    categories.append(category)
    quantities.append(quantity)

    more = input("Do you want to add more items? (y/n): ")

    if more=='n':
        if len(items) == 0:
            print("Inventory is empty.")
        print("")

        print("==================== CURRENT INVENTORY ====================")
        for i in range(len(items)):
            print("------------------------")
            print(f"Item:", items[i])
            print(f"Category:", categories[i]) 
            print(f"Quantity:", quantities[i])
        print("")

        print("=========================== INVENTORY SUMMARY ===========================")
       
        print("Total Different Items:", len(items))
        print("Explanation: you entered",len(items),"different items:",items,)
        print("")

        total_quantity = sum(quantities)
        print("Total Quantity in Stock:", total_quantity)
        print("Explanation: sum of all quantities :-",(quantities),"=",sum(quantities))
        print("")

        average = total_quantity / len(items)
        print("Average Quantity per Item:", round(average, 2))
        print("Explanation: Average =",(total_quantity),"total","/",len(items),"items")
        print("")

        max_index = quantities.index(max(quantities))
        print("Most Stocked Item:", items[max_index], f"({quantities[max_index]} units)")
        print("Explanation:",items[max_index],"has the hightest quantity among all the items.")
        print("")

        min_index = quantities.index(min(quantities))
        print("Least Stocked Item:", items[min_index], f"({quantities[min_index]} units)")
        print("Explanation:",items[min_index],"has the lowest quantity among all the items.")
        print("")
        print("-----------------------------------------------------------------------------------------")

        print("")
        print("Unique Categories in inventory:", set(categories))
        print("Explanation: Categories are taken from user input and converted to lowercase.")
        print("No duplicate are shown here.")
        print("")
        print("-----------------------------------------------------------------------------------------")

        print("")
        print("Items sorted by Quantity(High to Low):-")
        for category in sorted(set(categories)):
            print(f"Category: {category}")

            for i in range(len(items)):
                if categories[i] == category:
                    print(f"  - Item: {items[i]}, Quantity: {quantities[i]} Units")
        print("Explanation: Items are sorted using the quantity filed from highest to lowest.")
        print("")

        print("------------------------------------------------------------------------------------------")
        print("")
        print("Category in Alphabetical order:-")
        for r in range (i+1):
            for category in sorted(set(categories)):
                print((r),(category))
            break
        print("Explanation: The set of unique categories was sorted alphabetically for display.")
        
        print("")
        
        print("=========================END OF INVENTORY SUMMARY=========================")
        break
    else:
        print()