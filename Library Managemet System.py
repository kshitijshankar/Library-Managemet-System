''' 
1. Stock Book 
    - Book ID
    - Book Name
    - Book Author
    - Book Subject 
    - Book Available/Issued
2. Inventory Check
3. Issue Book 
    - Book ID
    - User ID
4. Return Book 
    - Book ID
5. Register User
    - User ID
    - User Name
    - User E mail 
    - User Gender
    - User Contact Details
6. List User
7. Issued Book Check 
'''

# Step 7: We need to save data. First we need to import the Library which is alredy imported
# Down one is Library Import 
import time

# Step 8 : We need to save Book Data we need to create the list of list for the
# Books,user,issued_books 

# ============================================================
# 1. 📚 BOOK DATA
# ============================================================
# [Book ID, Book Name, Author, Subject,Status]

books = [
    ["B001", "Python Basics", "Mark Lutz", "Python","Available"],
    ["B002", "SQL Fundamentals", "John Smith", "Database","Issued"],
    ["B003", "Data Analytics", "David Miller", "Data Analytics","Available"],
    ["B004", "Power BI Guide", "Robert Brown", "Business Intelligence","Issued"],
    ["B005", "Machine Learning", "Andrew Ng", "Machine Learning","Available"]
]

# ============================================================
# 2. 👥 USER DATA
# ============================================================
# [User ID, User Name, Email, Gender, Contact]

users = [
    ["U001", "Rahul Sharma", "rahul@gmail.com", "Male", "9876543210"],
    ["U002", "Priya Singh", "priya@gmail.com", "Female", "9876543211"],
    ["U003", "Amit Kumar", "amit@gmail.com", "Male", "9876543212"]
]

# ============================================================
# 3. 📕 ISSUED BOOK DATA
# ============================================================
# [User ID, Book ID]

issued_books = [
    ["U001", "B002"],
    ["U002", "B004"]
]

# Step 4: Define Function for all the options available in the LMS 

# 1.📚 Stock Book
# Step 11: we will  take the input of the book details 
# Then we will create the list of all the above input details 
# After that we will add the new_book list to the books Data  list available

def stock_book():
    print("\n📚 STOCK BOOK")
    print("=" * 40)
    
    book_id = input("🆔 Enter Book ID: ")
    book_name = input("📖 Enter Book Name: ")
    book_author = input("✍ Enter Book Author: ")
    book_subject = input("📚 Enter Book Subject: ")
    
    new_book = [book_id,
                book_name,
                book_author,
                book_subject,
                "Available"]
    books.append(new_book)
    print("\n✅ Book added successfully!")

# Step 9 : We will check here if book is issued or available using for condition 
# if status is available we can indicate with green if issued then with red 

# 📦 2. INVENTORY CHECK
def inventory_check():
    print("\n📦 INVENTORY CHECK")
    print("=" * 50)

    print("📚 Total Books:", len(books))
    print("\n📄 BOOK LIST")
    print("-" * 50)

    for book in books:
        print("🆔 Book ID:", book[0])
        print("📖 Book Name:", book[1])
        print("✍ Author:", book[2])
        print("📚 Subject:", book[3])
        if book[4] == "Available":
            print("🟢 Status: Available")
        else:
            print("🔴 Status: Issued")
        print("-" * 40)
        
        
# Step 14:We will  take the input of the issued_book data      
# 3.📕Issue Book 
def issue_book():
    print("\n📕 ISSUE BOOK")
    print("=" * 40)
    
    user_id = input("👤 Enter User ID: ")
    book_id = input("📚 Enter Book ID: ")
    
    # Step 15: User check If user exists 
    
    user_found = False
    for user in users:
        if user[0] == user_id:
            user_found=True
            break
        # Step 16 : What if user does not exist
    if user_found == False:
        print("❌ User not found.")
        return
    
    # Step 17 : Same for the BOOK ID we will do 
    book_found = False
    for book in books:
        if book[0] == book_id:
            book_found = True
            break
        # Step 18 : What if Book  does not 
    if book_found == False:
        print("❌ Book not found.")
        return
    
    #Step 19: Check wether book is alredy issued
    
    book_issued = False
    for issued in issued_books:
        if issued[1] == book_id:
            book_issued = True
            break
    if book_issued == True:
        print("❌ Book is already issued.")
        return
    
    # Step 20 : ISSued Book 
    issued_books.append([user_id, book_id])
    print("\n✅ Book issued successfully!")
        
            
# 4.🔄Return Book 
def return_book():
    print("\n🔄 RETURN BOOK")
    print("=" * 40)
    
    #Step 21: Take the input and checked wether the book is returned or not 
        
    book_id = input("📚 Enter Book ID: ")

    book_found = False

    for issued in issued_books:
        if issued[1] == book_id:
            issued_books.remove(issued)
            book_found = True
            print("✅ Book returned successfully!")
            break

    if book_found == False:
        print("❌ This book is not currently issued.")

# 5.👤Register User 
# Step 12: we will  take the input of the User Data  
# Then we will create the list of all the above input details 
# After that we will add the new_user list to the user Data  list available
# Exactaly what we did in Stocking books

def register_user():
    print("\n👤 REGISTER USER")
    print("=" * 40)
    
    user_id = input("🆔 Enter User ID: ")
    user_name = input("👤 Enter User Name: ")
    user_email = input("📧 Enter User Email: ")
    user_gender = input("⚥ Enter User Gender: ")
    user_contact = input("📱 Enter User Contact: ")

    new_user = [
                user_id,
                user_name,
                user_email,
                user_gender,
                user_contact
                ]
    users.append(new_user)
    print("\n✅ user registered successfully!")
    
    
# 6.👥List User 
def list_user():
    print("\n👥 LIST USERS")
    print("=" * 40)
    
# Step 10: We will print the users

    if len(users) == 0:
        print("❌ No users registered.")
    else:
            for user in users:
                print("🆔 User ID:", user[0])
                print("👤 User Name:", user[1])
                print("📧 Email:", user[2])
                print("⚥ Gender:", user[3])
                print("📱 Contact:", user[4])
                print("-" * 40)

    
# Step 13:If issued_book has 0 element then no books has been issued 
# otherwise issued the book

# 7.📕Issued Book Check 
def issued_book_check():
    print("\n📕 ISSUED BOOK CHECK")
    print("=" * 40)
    
    if len(issued_books) == 0:
        print("✅ No books are currently issued.")
    else:
        for issued in issued_books:
            print("👤 User ID:", issued[0])
            print("📚 Book ID:", issued[1])
            print("-" * 40)
            
# Step 1: Main Program 

while True:
    
        # Step 1: Print Options
        print("\n")
        print("=" * 50)
        print("📚 LIBRARY MANAGEMENT SYSTEM")
        print("=" * 50)

        print("1 ☐  📚 Stock Book")
        print("2 ☐  📦 Inventory Check")
        print("3 ☐  📕 Issue Book")
        print("4 ☐  🔄 Return Book")
        print("5 ☐  👤 Register User")
        print("6 ☐  👥 List User")
        print("7 ☐  📕 Issued Book Check")
        print("8 ☐  📔 Exit")
        
        # Step 2: What User want to do 
        choice = input("\n👉 Enter your choice: ")
        
        # Step 3 and Step 4 are same only: Check For Options to Stock Book 
        # we can make the function here also else or at top create Function to stock book
        
        # Step 5:
        # Choice 1
        if choice == '1':
            stock_book()
             
        # Choice 2
        elif choice == "2":
            inventory_check()

        # Choice 3
        elif choice == "3":
            issue_book()
            
        # Choice 4
        elif choice == "4":
            return_book()

        # Choice 5
        elif choice == "5":
            register_user()

        # Choice 6
        elif choice == "6":
            list_user()
            
        # Choice 7
        elif choice == "7":
            issued_book_check()

        # Choice 8
        elif choice == "8":
            print("\n📔 Thank you for using Library Management System!")
            break
        
        # Invalid Choice
        else:
            print("\n❌ Invalid choice!")
            print("⚠️ Please enter a number between 1 and 8.")
            
        # Step 6 : Its working very fast so to slow down we need to import Time at the top 
        
        time.sleep(5)