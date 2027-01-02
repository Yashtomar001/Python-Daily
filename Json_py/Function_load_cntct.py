# day13_json_save1_function_load_contacts.py

# 1. Function: load_contacts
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

# Try it
print(FILE)  # Output: values above