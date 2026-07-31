import news_api
import sys

print("\n============= HOT NEWS =============")
print("\nChoose an option")
print("1. Top Headlines")
print("2. Search News")
print("3. Category")
print("4. Country")
print("5. Exit")

try:
    choice = int(input("\nEnter your choice: "))
except ValueError:
    print("Invalid input. Please enter a number.")
    sys.exit()

if choice == 1:
    print("\n============ Top Headlines ============")
    news_api.top_headlines()

elif choice == 2:
    print("\n============= Search News =============")
    news_api.search_by()

elif choice == 3:
    print("\n============== Category ==============")
    news_api.search_via_category()

elif choice == 4:
    print("\n=============== Country ===============")
    news_api.search_by_country()
    
elif choice == 5:
    print("\nHave a nice day, bye!")
    sys.exit()

else:
    print("\nInvalid choice. Please select a valid option.")



