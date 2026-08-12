import os
import time

# কালার কনফিগারেশন
R = '\033[1;31m' # Red
Y = '\033[1;33m' # Yellow
B = '\033[1;34m' # Blue
P = '\033[1;35m' # Purple
C = '\033[1;36m' # Cyan
W = '\033[1;37m' # White
S = '\033[1;36m' # Sky Blue (Bold Cyan)
O = '\033[38;5;208m' # Orange
G = '\033[1;32m' # Green
RESET = '\033[0m'

# LOGO ভেরিয়েবলের আগে 'r' যুক্ত করা হয়েছে যাতে এরর না আসে
LOGO = rf"""
{C}  __  __ _____    _        _      ______     __
{C} |  \/  |  __ \  | |      / \    |___  /\ \   / /
{C} | \  / | |__) | | |     / _ \      / /  \ \_/ / 
{C} | |\/| |  _  /  | |    / ___ \    / /    \   /  
{C} | |  | | | \ \  | |___/ /   \ \  / /__    | |   
{C} |_|  |_|_|  \_\ |_____/_/     \_\/_____|   |_|   
  
{Y}      --- [ Developer: Masum Parvez ] ---
{P}      --- [ TERMUX ELITE HACKER TOOL ] ---
{RESET}"""

def clear():
    os.system("clear")

def banner():
    print(LOGO)

def login():
    clear()
    banner()
    password = "LAZY786"
    print(f"{W}\n[ SECURITY ACCESS ]")
    user_input = input(f"{B}Enter Access Key: {W}")
    if user_input == password:
        print(f"{C}\n[✔] Success! Entering System...")
        time.sleep(1.5)
        os.system("termux-open-url https://youtube.com/@mrlazyhacker2.0?si=D7hzXX7V__e9YpZe")
        os.system("termux-open-url https://t.me/mrlazyhackers")
        main_menu()
    else:
        print(f"{R}[✘] Unauthorized Access!")
        time.sleep(2)
        login()

def font_setup():
    clear()
    banner()
    print(f"{W}[1] {C}DejaVu Sans (Classic)")
    print(f"{W}[2] {C}Ubuntu Mono (Stylish)")
    print(f"{W}[3] {C}Fira Code (Modern)")
    print(f"{W}[4] {Y}Upload Own Font (.ttf path)")
    print(f"{W}[0] {R}Back")
    
    choice = input(f"\n{Y}Select Option: {W}")
    termux_dir = os.path.expanduser("~/.termux")
    if not os.path.exists(termux_dir): os.makedirs(termux_dir)

    if choice == '4':
        path = input(f"{B} Select Your Front Path-- (e.g. /sdcard/font.ttf): {W}")
        if os.path.exists(path):
            os.system(f"cp {path} {termux_dir}/font.ttf")
            os.system("termux-reload-settings")
            print(f"{C}[✔] Custom Font Applied!")
        else:
            print(f"{R}[✘] File Not Found!")
    elif choice in ['1', '2', '3']:
        urls = {
            "1": "https://github.com/google/fonts/raw/main/apache/dejavusansmono/DejaVuSansMono.ttf",
            "2": "https://github.com/google/fonts/raw/main/ufl/ubuntumono/UbuntuMono-Regular.ttf",
            "3": "https://github.com/tonsky/FiraCode/raw/master/distr/ttf/FiraCode-Regular.ttf"
        }
        print(f"{P}[!] Downloading Font...")
        os.system(f"curl -L {urls[choice]} -o {termux_dir}/font.ttf")
        os.system("termux-reload-settings")
        print(f"{C}[✔] Font Changed Successfully!")
    time.sleep(2)
    main_menu()

def banner_setup():
    clear()
    banner()
    print(f"{W}[1] {C}Random Banner (By Name)")
    print(f"{W}[2] {C}Custom Art (Paste Design)")
    print(f"{W}[0] {R}Back")
    
    choice = input(f"\n{Y}Select: {W}")
    
    hacker_prompt = 'export PS1="\\033[1;37m╔════[ \\033[1;36mMR-LAZY\\033[1;37m ]════╗\\033[1;33m\\w \\n\\033[1;37m╚════❯❯❯\\033[1;35m ~$\\033[0m "'

    if choice == '1':
        name = input(f"{B} Write Your Name Here:--{W}")
        cmd = f'clear\nfiglet -f slant "{name}" | lolcat\n{hacker_prompt}'
        with open(os.path.expanduser("~/.bashrc"), "w") as f:
            f.write(cmd)
        print(f"{P}[!] Banner & Hacker Prompt Applied!")
        
    elif choice == '2':
        print(f"{Y} Paste Your Design And Tap Ctrl+D --{W}")
        design = []
        while True:
            try:
                line = input()
                design.append(line)
            except EOFError: break
        full_design = "\\n".join(design)
        cmd = f'clear\necho -e "{full_design}"\n{hacker_prompt}'
        with open(os.path.expanduser("~/.bashrc"), "w") as f:
            f.write(cmd)
        print(f"{P}[!] Custom Art Applied!")
    time.sleep(2)
    main_menu()

def theme_setup():
    clear()
    banner()
    print(f"{W}[1] {C}Ghost White (Black BG)")
    print(f"{W}[2] {P}Neon Purple (Dark BG)")
    print(f"{W}[3] {C}Ocean Cyan (Deep Blue BG)")
    print(f"{W}[4] {R}Blood Red (Black BG)")
    print(f"{W}[5] {O}Monokai Pro (Filter Octagon)")
    print(f"{W}[6] {S}Deep Oceanic")
    print(f"{W}[0] {R}Back")
    
    choice = input(f"\n{Y}Select Theme: {W}")
    colors_file = os.path.expanduser("~/.termux/colors.properties")
    
    themes = {
        "1": "background: #000000\nforeground: #ffffff",
        "2": "background: #0d001a\nforeground: #bf00ff",
        "3": "background: #00050a\nforeground: #00ffff",
        "4": "background: #000000\nforeground: #ff0000",
        "5": "background: #282a3a\nforeground: #eaf2f1",
        "6": "background: #1b2b34\nforeground: #d8dee9"
    }

    if choice in themes:
        with open(colors_file, "w") as f:
            f.write(themes[choice])
        os.system("termux-reload-settings")
        print(f"{C}[✔] Theme Applied!")
    time.sleep(2)
    main_menu()

def main_menu():
    clear()
    banner()
    print(f"{W}[1] {C}Banner & Hacker Prompt")
    print(f"{W}[2] {C}Font Styles & Custom Upload")
    print(f"{W}[3] {C}Premium Themes")
    print(f"{W}[0] {R}Exit")
    print(f"{C}="*50)
    
    choice = input(f"{Y}Select Option: {W}")
    
    if choice == '1': banner_setup()
    elif choice == '2': font_setup()
    elif choice == '3': theme_setup()
    elif choice == '0': exit()
    else: main_menu()

if __name__ == "__main__":
    os.system("pkg install figlet curl ruby termux-api -y > /dev/null 2>&1")
    os.system("gem install lolcat > /dev/null 2>&1")
    login()
