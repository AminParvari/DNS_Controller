import os
# Name of the network interface to change DNS for
interface_name = "WiFi"

def show_menu():
    print("""------ Welcome to DNS Setter App ------
1. Set DNS
2. Remove DNS
3. Exit
""")

def set_dns(Primary_DNS, Secondary_DNS):
    # Set the primary DNS server
    os.system(f'netsh interface ip set dns name="{interface_name}" static {Primary_DNS}')
    os.system(f'netsh interface ip add dns name="{interface_name}" {Secondary_DNS} index=2')
    print(f"DNS changed.\nPrimary DNS: {Primary_DNS}, Secondary DNS: {Secondary_DNS}")

def remove_dns():
    # Revert DNS settings to automatic (DHCP)
    os.system(f'netsh interface ip set dns name="{interface_name}" dhcp')
    print("DNS Removed. Now using DHCP.")

def main():
    while True:
        show_menu()
        try:
            choice = int(input("Enter Your Choice: "))
        except:
            print("Please enter a number.")
            continue

        if choice == 1:
            Primary_DNS = input("Enter Primary DNS: ").strip()
            Secondary_DNS = input("Enter Secondary DNS: ").strip()
            set_dns(Primary_DNS, Secondary_DNS)

        elif choice == 2:
            remove_dns()
        
        elif choice == 3:
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
