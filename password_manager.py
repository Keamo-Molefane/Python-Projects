from cryptography.fernet import Fernet

'''
def write_key():
    key = Fernet.generate_key()
    with open("key.key","wb") as key_file:
        key_file.write(key)
'''

def load_key():
    file = open("key.key", "rb")
    key = file.read()
    file.close()
    return key

mas_pwd = input("What is the master password? ")
key = load_key() + mas_pwd.encode() #converts strings to bytes
fer = Fernet(key)


# key + password + text to encrypt = random text
# random text + key + password = text to enrypt

# we need two functions, one to write the key and the other to retrieve


def view():
    with open("passwords.txt","r") as f: 
        for line in f.readlines():
            data = line.rstrip()
            user, passw = data.split("|")
            print("user:",user, "Password:",fer.decrypt(passw.encode()).decode())

def add():
    name = input("Account Name: ")
    pwd = input("Password: ")

    with open("passwords.txt","a") as f: # "with" automatically opens and closes files
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n") 

#modes
#a(pend) - add something to the end of ann existing file or create a new one if it doesnt exist(flexible)
#w(write) - create a new file or override it if it exists
#r(read) - you cant write anything into file, just read

while True:

    mode = input("Would you like to add a new password or view existing ones? To quit, enter q (view/add): ").lower()
    if mode == "q":
        break

    elif mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalid mode.")
        continue