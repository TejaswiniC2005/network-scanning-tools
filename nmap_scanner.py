import subprocess
import sys

# function to check nmap installation
def check_nmap():
    try:
        subprocess.run(
            ["nmap", "-v"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        return True
    except:
        return False


# function to run scan
def run_scan(target, choice):

    # selecting scan type
    if choice == "1":
        cmd = ["nmap", "-sn", target]

    elif choice == "2":
        cmd = ["nmap", target]

    elif choice == "3":
        cmd = ["nmap", "-sV", target]

    elif choice == "4":
        cmd = ["nmap", "-O", target]

    else:
        print("Invalid choice")
        return

    try:
        print("\nScanning... please wait\n")

        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        print("Scan completed\n")
        print(result.stdout)

        # save option
        save = input("Save results to file? (y/n): ")

        if save == 'y':
            with open("nmap_output.txt", "w") as f:
                f.write(result.stdout)

            print("Saved to nmap_output.txt")

    except:
        print("Error during scan")


# main program
if __name__ == "__main__":

    print("=== Nmap Scanner ===")

    # checking nmap
    if not check_nmap():
        print("Nmap is not installed")
        sys.exit()

    print("Nmap is installed")

    target = input("Enter target IP or network: ")

    print("\nSelect scan type:")
    print("1. Host Discovery (-sn)")
    print("2. Port Scan")
    print("3. Service Version Detection (-sV)")
    print("4. OS Detection (-O)")

    choice = input("Enter choice: ")

    run_scan(target, choice)