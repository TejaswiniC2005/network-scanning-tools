import subprocess
import platform
import re

# function to get arp table
def get_arp_table():
    os_name = platform.system()

    if os_name == "Windows":
        cmd = ["arp", "-a"]
    else:
        cmd = ["arp", "-n"]

    try:
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        return result.stdout

    except:
        print("Error while getting ARP table")
        return None


# function to parse arp output
def parse_output(output):
    entries = []

    # extracting IP and MAC (works for Kali/Linux)
    pattern = r'(\d+\.\d+\.\d+\.\d+).*?([a-fA-F0-9:]{17})'

    matches = re.findall(pattern, output)

    for m in matches:
        ip = m[0]
        mac = m[1]
        entries.append((ip, mac))

    return entries


# function to display result
def display(entries):
    print("\nIP Address\t\tMAC Address")
    print("---------------------------------------")

    for ip, mac in entries:
        print(ip, "\t", mac)

    print("\nTotal entries:", len(entries))


# main program
if __name__ == "__main__":

    print("=== ARP Scanner ===")
    print("Scanning ARP table...")

    output = get_arp_table()

    if output:
        entries = parse_output(output)

        if len(entries) == 0:
            print("No entries found")
        else:
            display(entries)

        # option to save file
        choice = input("Save to file? (y/n): ")

        if choice == 'y':
            with open("arp_output.txt", "w") as f:
                for ip, mac in entries:
                    f.write(ip + " " + mac + "\n")

            print("Saved to arp_output.txt")