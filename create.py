# ---------------------------------------------------------------------------------------------------------------------
# importuri
import os
import shutil

# ---------------------------------------------------------------------------------------------------------------------
# Variabile 

help_file = "create_help.txt"

# ---------------------------------------------------------------------------------------------------------------------
# Functi interne
def clear_screen():
    os.system("cls")

def write_mode(filename):
    clear_screen()
    file_content = [] 
    
    print(f"[{filename}.txt]")
    print("/es - exit and save")
    while True:
        user_input = input("W # ")
        
        if user_input.strip() == "/es":
            clear_screen()
            break
        else:
            file_content.append(user_input)

    with open(f"{filename}.txt", "w", encoding="utf-8") as f:
        for line in file_content:
            f.write(line + "\n")

def delete_file(filename):
    
        print("[!] Atentie esti sigur ca vrei sa stergi acest fisier?")
        print(f"Se va sterge [{filename}]")
        while True:
            user_input = input("(y/n) : ").strip()
                
            if user_input == "":
                continue 
            elif user_input == "y":
                try: 
                    os.remove(f"{filename}.txt")
                    print(f"[-] Fisierul [{filename}] a fost sters")
                    clear_screen()
                    break
                except Exception as e:
                    print(f"[!] A apaut o eroare la stergerea fisierului [{filename}] : {e}")
                    break
            elif user_input == "n":
                clear_screen()
                break
            else: 
                print("[-] Comanda incorecta . Alege y - yes si n - no")
    
    
def delete_folder(foldername):
    
    if not os.path.exists(foldername):
        print("[!] Atentie esti sigur ca vrei sa stergi acest folder?")
        print(f"Se va sterge [{foldername}]")
        while True:
            user_input = input("(y/n) : ").strip()
                
            if user_input == "":
                continue 
            elif user_input == "y":
                try: 
                    shutil.rmtree(foldername)
                    print(f"[-] Folderul [{foldername}] a fost sters")
                    clear_screen()
                    break
                except Exception as e:
                    print(f"[!] A apaut o eroare la stergerea folderului [{foldername}] : {e}")
                    break
            elif user_input == "n":
                clear_screen()
                break
            else: 
                print("[-] Comanda incorecta . Alege y - yes si n - no")
    else:
        print(f"[!] Folderul [{foldername}] nu exita")

def create_folder(foldername):
    
    if not os.path.exists(foldername):
        os.mkdir(foldername)
        print(f"[-] Folderul [{foldername}] a fost creat")
    else:
        print(f"[!] Folderul [{foldername}] deja exista")
                    
def read_show_help():
    clear_screen()
    try:
        with open(help_file,"r") as f:
            content = f.read()
            print(content)
    except Exception as e:
        print(f"[!] Erroare la citirea fisierului : {e}")                    

# ---------------------------------------------------------------------------------------------------------------------
# Menu while

def main():
    clear_screen()
    print("Bun venit in scritorul de fisiere")
    print("Aici poti scrie fisiere pentru tine si apoi le citit/cauta in shell")
    while True:
        user_input = input("Main # ").strip()
        words = user_input.split()
        args = words[1:]
        
        if user_input == "": 
            continue
        elif words[0] == "w":
            if len(args) >= 1:
                if args[0] == "-f":
                    if len(args) > 1:
                        folder_name = args[1]
                        create_folder(folder_name)
                    else:
                        print("[-] Trebuie să introduci numele folderului.")
                else:
                    file_name = args[0]
                    write_mode(file_name)
            else:
                print("[-] Trebuie să introduci un argument.")
                print("[-] w -f foldername")
                print("[=] w filename")
        elif user_input == "help":
            read_show_help()
        elif user_input == "clear":
            clear_screen()
        elif words[0] == "del":
            if len(args) >= 1:
                if args[0] == "-f":
                    if len(args) > 1:
                        folder_name = args[1]
                        delete_folder(folder_name)
                    else:
                        print("[-] Trebuie să introduci numele folderului.")
                else:
                    file_name = args[0]
                    delete_file(file_name)
            else:
                print("[-] Trebuie să introduci un argument.")
        elif user_input == "exit":
            clear_screen()
            break
        else: 
            print("[!] Comanda necunoscuta.")
# ---------------------------------------------------------------------------------------------------------------------
# run

if __name__ == "__main__":
    main()
