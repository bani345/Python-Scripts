import subprocess

# Terraform directory ka path
terraform_dir = "/home/bani/Python/terra-automate/Wanderlust-Mega-Project/terraform"

def run_terraform(command):
    """Terraform command run karne ka function"""
    try:
        result = subprocess.run(command, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return result.stdout.decode()
    except subprocess.CalledProcessError as e:
        return e.stderr.decode()

# Commands
init_cmd = f"terraform -chdir={terraform_dir} init"
plan_cmd = f"terraform -chdir={terraform_dir} plan"
apply_cmd = f"terraform -chdir={terraform_dir} apply -auto-approve"
destroy_cmd = f"terraform -chdir={terraform_dir} destroy -auto-approve"

# User choice
print("Choose an action:")
print("1. Init")
print("2. Plan")
print("3. Apply")
print("4. Destroy")

choice = input("Enter your choice (1-4): ")

if choice == "1":
    print(run_terraform(init_cmd))
elif choice == "2":
    print(run_terraform(plan_cmd))
elif choice == "3":
    print(run_terraform(apply_cmd))
elif choice == "4":
    print(run_terraform(destroy_cmd))
else:
    print("Invalid choice")
