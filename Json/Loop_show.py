# day13_json_save2_loop_show_output.py

# Setup (runs alone)
import json                                 # bring library in
FILE = "contacts.json"                      # store in FILE
def load_contacts():                        # define function
    try:                                    # try risky code
        with open(FILE, "r") as f:          # open safely, auto-close
            return json.load(f)             # return answer
    except FileNotFoundError:               # error? do this
        print("No contacts file yet - starting empty.")  # show output
        return []                           # return answer
    except json.JSONDecodeError:            # error? do this
        print("Contacts file is damaged - starting empty.")  # show output
        return []                           # return answer
def save_contacts(contacts):                # define function
    with open(FILE, "w") as f:              # open safely, auto-close
        json.dump(contacts, f, indent=2)    # run step

# 2. Loop + show output
contacts = load_contacts()                  # store in contacts

if not contacts:                            # check condition
    contacts = [                            # store in contacts
        {"name": "Yash", "phone": "9999999999"},  # run step
        {"name": "Rahul", "phone": "8888888888"},  # run step
    ]                                       # end of block
    save_contacts(contacts)                 # run step

for contact in contacts:                    # repeat each item
    print(f"{contact['name']}: {contact['phone']}")  # show output

print("Loaded", len(contacts), "contacts")  # show output