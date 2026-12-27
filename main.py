from datetime import datetime
import random

FILE_NAME = "members.txt"
members = []
membership_TYPE = {
    "Silver": 150000,
    "Gold": 250000,
    "Platinum": 400000
}

def read_members():
    members.clear()
    try:
        with open(FILE_NAME, 'r') as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split("#")

                member = {
                    "id": parts[0],
                    "name": parts[1],
                    "phone":  parts[2], 
                    "birth_year": int(parts [3]),
                    "membership": parts[4],
                    "duration": int(parts[5]),
                    "total_fee": int(parts[6])
                }
                members.append(member)

    except FileNotFoundError:
        print("File members.txt not found")

def view_members():
    if len(members) == 0:
        print("No member has registered yet.")
        return False

    print(
        f"{'No':<4} {'Member ID':<10} {'Name':<18} "
        f"{'Phone':<12} {'Birth Year':<12} {'Membership':<12} "
        f"{'Duration':<12} {'Total Fee':<15}"
    )
    sorted_member = sorted(members, key=lambda members: members['total_fee'], reverse=True)

    # cara ke 1 untuk menampilkan seluruh isi dari members
    for number, member in enumerate(sorted_member, start=1):
        print(
        f"{number:<4} {member['id']:<10} {member['name']:<18}"
        f"{member['phone']:<12} {member['birth_year']:<12} {member['membership']:<10} "
        f"{member['duration']:<12} {member['total_fee']:<15}"
        )
    return True

    # cara ke 2 untuk menampilkan seluruh isi dari members
    # menampilkan seluruh member
    # for i in range(len(members)):
    #     print(f"\n{i+1}=====================")
    #     member = members[i]
    #     for key, value in member.items():
    #         print(f"{key}\t:{value}")
    #     age = datetime.now().year - member['birth_year']
    #     print(f"Age\t:{age}")
    # return True

def insert_member():
    if len(members) == 10000:
        print("Member is full")
        return 
    name = ""
    phone_number = ""
    birth_year = ""
    membership_type = ""
    duration = ""

    print("=== Insert Member ===")
    while True:
        name = input("Member Name (3-25 char, letters only): ")
        if not(3 <= len(name) <= 25):
            print("Member name must be 3-25 characters!")
        elif not(name.replace(" ", "").isalpha()):
            print("Member name must be letters only!")
        else:
            name = name.title()
            break

    while True:
        phone_number = input("Phone Number (digits only, start with 08, 10-13 digits): ")
        if not(phone_number.isdigit()):
            print("Phone number must be digits only!")
        elif not(phone_number.startswith("08")):
            print("Phone number must start with  08")
        elif not(10 <= len(phone_number) <= 13):
            print("Phone number must be 10-13 digits")
        else:
            break

    while True:
        birth_year = input("Birth Year (digits only, age must be 15 - 70): ").strip()
        if not(birth_year.isdigit()):
            print("Birth year must be digits only!")
        elif not(15 <= datetime.now().year - int(birth_year) <= 70):
            print("Age must be 15 to 70!")
        else:
            birth_year = int(birth_year)
            break

    while True:
        membership_type = input("Membership Type (Silver, Gold, Platinum): ")
        if not(membership_type.lower().capitalize() in membership_TYPE):
            print("Membership type not exist!")
        else:
            membership_type = membership_type.lower().capitalize()
            break

    while True:
        duration = input("Duration (only digits, 1-12): ")
        if not(duration.isdigit()):
            print("Duration must be digits only!")
        elif not(1 <= int(duration) <= 12):
            print("Duration must be between 1-12!")
        else:
            duration = int(duration)
            break

    member_id = generate_id()

    discount = 1
    if duration >= 6:
        discount = 0.9
    total_fee = membership_TYPE[membership_type] * duration * discount

    new_member = {
        "id": member_id,
        "name": name,
        "phone":  phone_number,
        "birth_year": birth_year,
        "membership": membership_type,
        "duration": duration,
        "total_fee": int(total_fee)
    }
    print(f"\n=== New Member ===")
    print(f"Member ID      : {new_member['id']}")
    print(f"Member Name : {new_member['name']}")
    print(f"Phone     : {new_member['phone']}")
    print(f"Birth Year    : {new_member['birth_year']}")
    print(f"Membership     : {new_member['membership']}")
    print(f"Duration    : {new_member['duration']}")
    print(f"Total Fee  : {new_member['total_fee']}")

    members.append(new_member) # memasukkan new_member ke list of dictionary members
    save_member() 
    print("\n== Insert Success ==")

def save_member():
    with open(FILE_NAME, "w") as file:
        for member in members:
            file.write(f"{member['id']}#{member['name']}#{member['phone']}#{member['birth_year']}#{member['membership']}#{member['duration']}#{member['total_fee']}\n")

def generate_id():
    # unique 
    # 4 angka
    # zifill => string function. contohnya: zfill(3) => 001, 002
    while True:
        new_id = "ID" + str(random.randint(0, 9999)).zfill(4) 
        same_id = False

        # cara ke 1 untuk mengecek id unique
        for member in members:
            if member['ID'] == new_id:
                same_id = True
                break

        if same_id == False:    
            return new_id
        
        # cara ke 2 untuk mengecek id unique
        # duplicate = False
        # for m in members:
        #     if m['id'] == new_id:
        #         duplicate = True
        #         break
        # if not(duplicate):
        #     return new_id

# cara 1 update member berdasarkan baris pada view member  
# def update_member():
#     if view_members():
#         print("\n=== UPDATE MEMBER ===")

#         while True:
#             row_input = input("Choose row number: ")

#             if row_input.isdigit() and 1 <= int(row_input) <= len(members):
#                 index = int(row_input) - 1
#                 selected_member = members[index]

#                 # Simpan data awal sebelum diubah
#                 original_member = selected_member.copy()

#                 print("\n=== UPDATE MEMBER ===")
#                 print("Press Enter to keep the current value.")

#                 # 1. MEMBER NAME
#                 while True:
#                     name = input(f"Member Name [{selected_member['name']}]: ")

#                     if name == "":
#                         break
#                     elif not(3 <= len(name) <= 25):
#                         print("Member name must be 3-25 characters!")
#                     elif not(name.replace(" ", "").isalpha):
#                         print("Member name must be letters only!")
#                     else:
#                         selected_member["name"] = name.title()
#                         break

#                 # 2. PHONE NUMBER
#                 while True:
#                     phone_number = input(f"Phone Number [{selected_member['phone']}]: ")

#                     if phone_number == "":
#                         break
#                     elif not(phone_number.isdigit()):
#                         print("Phone number must be digits only!")
#                     elif not(phone_number.startswith("08")):
#                         print("Phone number must start with  08")
#                     elif not(10 <= len(phone_number) <= 13):
#                         print("Phone number must be 10-13 digits")
#                     else:
#                         selected_member["phone"] = phone_number
#                         break

#                 # 3. BIRTH YEAR
#                 while True:
#                     birth_year = input(f"Birth Year [{selected_member['birth_year']}]: ").strip()

#                     if birth_year == "":
#                         break
#                     elif not(birth_year.isdigit()):
#                         print("Birth year must be digits only!")
#                     elif not(15 <= datetime.now().year - int(birth_year) <= 70):
#                         print("Age must be 15 to 70!")
#                     else:
#                         selected_member['birth_year'] = int(birth_year)
#                         break

#                 # 4. MEMBERSHIP TYPE
#                 while True:
#                     membership_type = input(f"Membership Type [{selected_member['membership']}]: ")

#                     if membership_type == "":
#                         break
#                     elif not(membership_type.lower().capitalize() in membership_TYPE):
#                         print("Membership type not exist!")
#                     else:
#                         selected_member["membership"] = membership_type.lower().capitalize()
#                         break

#                 # 5. DURATION
#                 while True:
#                     duration = input(f"Duration [{selected_member['duration']}]: ")

#                     if duration == "":
#                         break
#                     elif not(duration.isdigit()):
#                         print("Duration must be digits only!")
#                     elif not(1 <= int(duration) <= 12):
#                         print("Duration must be between 1-12!")
#                     else:
#                         selected_member["duration"] = int(duration)
#                         break

#                 # Hitung ulang total fee
#                 discount = 1
#                 if selected_member["duration"] >= 6:
#                     discount = 0.9
#                 selected_member["total_fee"] = membership_TYPE[selected_member["membership"]] * selected_member["duration"] * discount

#                 # Tampilkan hasil perubahan
#                 print("\n=== UPDATE CONFIRMATION ===")
#                 for key, value in selected_member.items():
#                     print(f"{key}\t: {value}")

#                 # Konfirmasi perubahan
#                 while True:
#                     confirmation = input("\nConfirm update [Y/N]: ")

#                     if confirmation.lower() == "y":
#                         save_member()
#                         print("Member updated successfully!")
#                         break

#                     elif confirmation.lower() == "n":
#                         members[index] = original_member
#                         print("Update cancelled!")
#                         break

#                     else:
#                         print("Please enter Y or N!")
#                 # keluar dari confirm
#                 break
#             else:
#                 print("Invalid row number!")

# # cara 2 update member berdasarkan id 
# def update_member():
#     if view_members():
#         print("\n=== UPDATE MEMBER ===")

#         while True:
#             id_input = input("Insert the ID Member: ")
#             member_found = False

#             for member in members:
#                 if member['id'] == id_input:
#                     member_found = True

#                     selected_member = member
#                     original_member = selected_member.copy()

#                     print("\n=== UPDATE MEMBER ===")
#                     print("Press Enter to keep the current value.")

#                     # 1. MEMBER NAME
#                     while True:
#                         name = input(f"Member Name [{selected_member['name']}]: ")

#                         if name == "":
#                             break
#                         elif not(3 <= len(name) <= 25):
#                             print("Member name must be 3-25 characters!")
#                         elif not(name.replace(" ", "").isalpha):
#                             print("Member name must be letters only!")
#                         else:
#                             selected_member["name"] = name.title()
#                             break

#                     # 2. PHONE NUMBER
#                     while True:
#                         phone_number = input(f"Phone Number [{selected_member['phone']}]: ")

#                         if phone_number == "":
#                             break
#                         elif not(phone_number.isdigit()):
#                             print("Phone number must be digits only!")
#                         elif not(phone_number.startswith("08")):
#                             print("Phone number must start with  08")
#                         elif not(10 <= len(phone_number) <= 13):
#                             print("Phone number must be 10-13 digits")
#                         else:
#                             selected_member["phone"] = phone_number
#                             break

#                     # 3. BIRTH YEAR
#                     while True:
#                         birth_year = input(f"Birth Year [{selected_member['birth_year']}]: ").strip()

#                         if birth_year == "":
#                             break
#                         elif not(birth_year.isdigit()):
#                             print("Birth year must be digits only!")
#                         elif not(15 <= datetime.now().year - int(birth_year) <= 70):
#                             print("Age must be 15 to 70!")
#                         else:
#                             selected_member['birth_year'] = int(birth_year)
#                             break

#                     # 4. MEMBERSHIP TYPE
#                     while True:
#                         membership_type = input(f"Membership Type [{selected_member['membership']}]: ")

#                         if membership_type == "":
#                             break
#                         elif not(membership_type.lower().capitalize() in membership_TYPE):
#                             print("Membership type not exist!")
#                         else:
#                             selected_member["membership"] = membership_type.lower().capitalize()
#                             break

#                     # 5. DURATION
#                     while True:
#                         duration = input(f"Duration [{selected_member['duration']}]: ")

#                         if duration == "":
#                             break
#                         elif not(duration.isdigit()):
#                             print("Duration must be digits only!")
#                         elif not(1 <= int(duration) <= 12):
#                             print("Duration must be between 1-12!")
#                         else:
#                             selected_member["duration"] = int(duration)
#                             break

#                     # Hitung ulang total fee
#                     discount = 1
#                     if selected_member["duration"] >= 6:
#                         discount = 0.9
#                     selected_member["total_fee"] = membership_TYPE[selected_member["membership"]] * selected_member["duration"] * discount

#                     # Tampilkan hasil perubahan
#                     print("\n=== UPDATE CONFIRMATION ===")
#                     for key, value in selected_member.items():
#                         print(f"{key}\t: {value}")

#                     # Konfirmasi perubahan
#                     while True:
#                         confirmation = input("\nConfirm update [Y/N]: ")

#                         match confirmation.lower():
#                             case "y":
#                                 save_member()
#                                 print("Member updated successfully!")
#                                 break

#                             case "n":
#                                 member = original_member
#                                 print("Update cancelled!")
#                                 break

#                             case _:
#                                 print("Please enter Y or N!")
#                     # keluar dari confirm
#                     break

#             if member_found == True:
#                 break
#             elif member_found == False:
#                 print("Invalid ID")

# cara 3 update member berdasarkan id ataupun row
def update_member():
    if view_members():
        print("\n=== UPDATE MEMBER ===")

        while True:
            id_input = input("Insert the ID Member or row: ")
            member_found = False

            if id_input.startswith("ID"):
                for member in members:
                    if member['id'] == id_input:
                        member_found = True

                        selected_member = member
                        original_member = selected_member.copy()

                        logika_update(selected_member, original_member)
                    
                if member_found == True:
                   return
                else:
                    print("Invalid ID")

            elif id_input.isdigit() and 1 <= int(id_input) <= len(members):

                index = int(id_input) - 1
                selected_member = members[index]

                # Simpan data awal sebelum diubah
                original_member = selected_member.copy()

                logika_update(selected_member, original_member)
                return
            else:
                print("Invalid Row")  

                        
def logika_update(selected_member, original_member):
    print("\n=== UPDATE MEMBER ===")
    print("Press Enter to keep the current value.")

    # 1. MEMBER NAME
    while True:
        name = input(f"Member Name [{selected_member['name']}]: ")

        if name == "":
            break
        elif not(3 <= len(name) <= 25):
            print("Member name must be 3-25 characters!")
        elif not(name.replace(" ", "").isalpha):
            print("Member name must be letters only!")
        else:
            selected_member["name"] = name.title()
            break

    # 2. PHONE NUMBER
    while True:
        phone_number = input(f"Phone Number [{selected_member['phone']}]: ")

        if phone_number == "":
            break
        elif not(phone_number.isdigit()):
            print("Phone number must be digits only!")
        elif not(phone_number.startswith("08")):
            print("Phone number must start with  08")
        elif not(10 <= len(phone_number) <= 13):
            print("Phone number must be 10-13 digits")
        else:
            selected_member["phone"] = phone_number
            break

    # 3. BIRTH YEAR
    while True:
        birth_year = input(f"Birth Year [{selected_member['birth_year']}]: ").strip()

        if birth_year == "":
            break
        elif not(birth_year.isdigit()):
            print("Birth year must be digits only!")
        elif not(15 <= datetime.now().year - int(birth_year) <= 70):
            print("Age must be 15 to 70!")
        else:
            selected_member['birth_year'] = int(birth_year)
            break

    # 4. MEMBERSHIP TYPE
    while True:
        membership_type = input(f"Membership Type [{selected_member['membership']}]: ")

        if membership_type == "":
            break
        elif not(membership_type.lower().capitalize() in membership_TYPE):
            print("Membership type not exist!")
        else:
            selected_member["membership"] = membership_type.lower().capitalize()
            break

    # 5. DURATION
    while True:
        duration = input(f"Duration [{selected_member['duration']}]: ")

        if duration == "":
            break
        elif not(duration.isdigit()):
            print("Duration must be digits only!")
        elif not(1 <= int(duration) <= 12):
            print("Duration must be between 1-12!")
        else:
            selected_member["duration"] = int(duration)
            break

    # Hitung ulang total fee
    discount = 1
    if selected_member["duration"] >= 6:
        discount = 0.9
    selected_member["total_fee"] = int(membership_TYPE[selected_member["membership"]] * selected_member["duration"] * discount
)
    # Tampilkan hasil perubahan
    print("\n=== UPDATE CONFIRMATION ===")
    for key, value in selected_member.items():
        print(f"{key}\t: {value}")

    # Konfirmasi perubahan
    while True:
        confirmation = input("\nConfirm update [Y/N]: ")

        match confirmation.lower():
            case "y":
                save_member()
                print("Member updated successfully!")
                break

            case "n":
                selected_member.update(original_member)
                print("Update cancelled!")
                break

            case _:
                print("Please enter Y or N!")

def delete_member():
    if view_members():
        print("\n=== DELETE MEMBER ===")
            
        while True:
            id_input = input("Insert the ID Member: ")
            member_found = False

            for member in members:
                if member['id'] == id_input:
                    member_found = True
                    while True:
                        confirmation = input("\nConfirm delete [Y | N]: ")

                        match confirmation.lower():
                            case "y":
                                members.remove(member)
                                save_member()
                                print("Order deleted successfully!")
                                break
                            case "n":
                                print("Delete cancelled.")
                                break
                            case _:
                                print("Please enter Y or N!")
                    
            if member_found == True:
                break
            elif member_found == False:
                print("Invalid ID")

read_members()

while(True):
    print("\n=== Selamat Datang ===")
    print("1. View Member")
    print("2. Insert Member")
    print("3. Update Member")
    print("4. Delete Member")
    print("5. Quit")
    choice  = input("Choice >> ")

    match choice:
        case "1":
            view_members()
            input("Press Enter to Continue...")
        case "2":
            insert_member()
            input("Press Enter to Continue...")
        case "3":
            update_member()
            input("Press Enter to Continue...")
        case "4":
                delete_member()
                input("Press Enter to Continue...")
        case '5':
            print("Terima Kasih")
            break
        case _:
            print("Invalid")