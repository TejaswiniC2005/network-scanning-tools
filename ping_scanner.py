import subprocess
import platform
import re

# this function runs ping command
def scan_host(host):
    os_name = platform.system()

    # different parameter for windows and linux
    if os_name == "Windows":
        count = "-n"
    else:
        count = "-c"

    try:
        result = subprocess.run(
            ["ping", count, "4", host],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        return result.stdout

    except:
        print("Some error occurred")
        return None


# this function checks output
def parse_output(output):

    status = "Not Reachable"

    # checking TTL in output
    if output and "ttl" in output.lower():
        status = "Reachable"

    avg_time = None

    # trying to extract avg time (linux style)
    # extracting avg time from linux output
    match = re.search(r'=\s*(\d+\.\d+)/(\d+\.\d+)/(\d+\.\d+)', output)
    if match:
       avg_time = match.group(2)
    

    return status, avg_time


# displaying result
def display(host, status, avg_time):
    print("\nHost:", host)
    print("Status:", status)

    if avg_time:
        print("Average Time:", avg_time)
    else:
        print("Average Time not found")


# main program
if __name__ == "__main__":

    print("=== Ping Scanner ===")

    choice = input("Ping single host? (y/n): ")

    if choice == 'y':
        host = input("Enter hostname or IP: ")

        output = scan_host(host)

        status, avg_time = parse_output(output)

        display(host, status, avg_time)

    else:
        hosts = input("Enter multiple hosts separated by comma: ").split(',')

        for h in hosts:
            host = h.strip()

            output = scan_host(host)

            status, avg_time = parse_output(output)

            display(host, status, avg_time)