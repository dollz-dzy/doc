# ---------------------------------------------------------------------------------------------------------------------
# importuri

from pathlib import Path
import os
import sys
import subprocess

# ---------------------------------------------------------------------------------------------------------------------
# variabile 

root_folder = "docs"
restart_script = "restart.bat"
help_file = "help.txt"

# ---------------------------------------------------------------------------------------------------------------------
# functii interne

def clear_screen():
    os.system("cls")
    
def clean_line():
    print("")
    
def repornire():
    
    print("[-] Reporneste shell-ul")

    with open(restart_script, "w") as f:
        f.write(f'@echo off\n')
        f.write(f'py shell.py\n') 

    os.startfile(restart_script)
    sys.exit()
        
def run_auto_run():
    subprocess.run([".autorun.cmd"])

def read_show_help():
    clear_screen()
    try:
        with open(help_file,"r") as f:
            content = f.read()
            print(content)
    except Exception as e:
        print(f"[!] Erroare la citirea fisierului : {e}")
        
# ---------------------------------------------------------------------------------------------------------------------
# Citire si afisare continut


def read_content(file):
    try:
        with open(file, "r") as f:
            content = f.read()

            if content.strip() == "":
                print(f"[-] Acest fisier este gol")
            else:
                clean_line()
                print(content)
                clean_line()
            
    except Exception as e:
        print(f"[!] Eroare la citirea continutului : {e}")


# ---------------------------------------------------------------------------------------------------------------------
# cautare in fisire si continut

def search_file(keywords):
    p = Path(root_folder)
    found = []

    for f in p.rglob("*"):
        if f.is_file():
            relative_path = f.relative_to(p)
            subfolders = list(relative_path.parents)[:-1]
            subfolder_str = "/".join(reversed([s.name for s in subfolders]))
            if subfolder_str == "":
                subfolder_str = "."

            file_tuple = (f.name, subfolder_str)

            if file_tuple in found:
                continue

            matched = False
            first_10_words = None

            if keywords:
                if any(kw.lower() in f.name.lower() for kw in keywords):
                    matched = True

            if keywords and not matched: 
                try:
                    with f.open("r", errors="ignore") as file:
                        text = file.read()
                        if any(kw.lower() in text.lower() for kw in keywords):
                            matched = True
                            words_in_file = text.split()
                            first_10_words = words_in_file[:10]
                except Exception as e:
                    print(f"[!] Nu am putut deschide {f}: {e}")
                    
            if matched and first_10_words is None:
                try:
                    with f.open("r", errors="ignore") as file:
                        text = file.read(4096)
                        words_in_file = text.split()
                        if words_in_file:
                            first_10_words = words_in_file[:10]
                except Exception:
                    first_10_words = None

            if matched:
                found.append((f.name, subfolder_str, first_10_words))

    if found:
        clear_screen()
        for fname, subfolder, first_10 in found:
            if subfolder == ".":
                display_name = fname
            else:
                display_name = f"{subfolder}/{fname}"
            
            if first_10:
                print(f"{display_name} ({' '.join(first_10)})")
            else:
                print(display_name)
    else:
        print("[!] Nu sa gasit niciun fisier")
        
    clean_line()
    
# ---------------------------------------------------------------------------------------------------------------------
# main loop
    
def main():
    while True:
        
        user_input = input("# ").strip().lower()
        words = user_input.split()
        args = words[1:]
        
        if user_input == "":
            continue
        elif words[0] == "read":
            if args:
                file_name = args[0]
                read_content(f"{root_folder}/{file_name}")
            else: 
                print(f"[-] Trebuie sa introduci numele fisierului")
        elif user_input == "help":
            read_show_help()
        elif user_input in ("clear","cls"):
            clear_screen()  
        elif user_input in ("restart","-r"):
            repornire()
        elif user_input == "create":
            os.system("python create.py")
        elif user_input in ("exit","quit","q"):
            clear_screen()
            run_auto_run()
            break
            
        else:
            search_file(words)

# ---------------------------------------------------------------------------------------------------------------------
# boot

def boot():
    boot_erros = []
    
    if os.path.exists(restart_script):
        os.remove(restart_script)
        print(f"[-] Fisierul ({restart_script}) a fost sters")
    else:
        print(f"[-] Fisierul ({restart_script}) nu a fost gasit")
        
    if os.path.exists(help_file):
        print(f"[-] Fisierul ({help_file}) sa gasit")
    else:
        boot_erros.append(f"[-] Fisierul ({help_file}) nu a fost gasit")
    
    p = Path(root_folder)
    
    if p.exists() and p.is_dir():
        print(f"[-] Folderul /docs a fost gasit")
    else: 
        boot_erros.append("[!] Nu sa gasit folderul /docs")
        
    # boot_erros.append("[!] Eroare test")
    # boot_erros.append("[+] Mesaj informativ util")
        
    if not boot_erros:
        clear_screen()
        main()
    else: 
        clear_screen()
        print("[!] Eroare la pornire jocului")
        print("Motivele sunt: ")
        clean_line()
        for err in boot_erros:
            print(f"    {err}")

# ---------------------------------------------------------------------------------------------------------------------
# Pornire fisier

if __name__ == "__main__":
    boot()