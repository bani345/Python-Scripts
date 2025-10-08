# OS aur datetime libraries import kar rahe hain
import os
import datetime

# 1. Function: kisi bhi system command ko run karne ke liye
def run_command(command):
    # os.system() se system ka command run hota hai aur uska output terminal par show hota hai
    print(f"Running command: {command}")
    os.system(command)

# 2. Function: RAM ki info check karne ke liye
def check_ram():
    print("RAM info:")
    os.system("free -h")

# 3. Function: current date & time show karne ke liye (Python ki datetime library se)
def show_date_time():
    # datetime.datetime.today() se current date & time milta hai (Python ke andar se)
    return datetime.datetime.today()

# --- Script ka main part ---

# System commands run karna (OS library se)
run_command("uptime")         # System ki uptime show karega
run_command("ls -l")          # Current directory ki files show karega
run_command("pwd")            # Current directory ka path show karega
run_command("whoami")         # Current user ka naam show karega
run_command("echo Hello, World!") # Simple message print karega

# RAM ki info check karna
check_ram()

# Python ki datetime library se date & time show karna
print("Python datetime se date & time:", show_date_time())

# OS ki command se date show karna
print("OS command se date:")
run_command("date")
