import socket
import ipaddress
import sys

select_mode = True
invalid_port_entry = "\033[31m########### Please Enter A Valid Port Number (1-65535) ###########\033[0m\n"

print("""

██████╗  ██████╗ ██████╗ ████████╗    ███████╗ ██████╗ █████╗ ███╗   ██╗███╗   ██╗███████╗██████╗ 
██╔══██╗██╔═══██╗██╔══██╗╚══██╔══╝    ██╔════╝██╔════╝██╔══██╗████╗  ██║████╗  ██║██╔════╝██╔══██╗
██████╔╝██║   ██║██████╔╝   ██║       ███████╗██║     ███████║██╔██╗ ██║██╔██╗ ██║█████╗  ██████╔╝
██╔═══╝ ██║   ██║██╔══██╗   ██║       ╚════██║██║     ██╔══██║██║╚██╗██║██║╚██╗██║██╔══╝  ██╔══██╗
██║     ╚██████╔╝██║  ██║   ██║       ███████║╚██████╗██║  ██║██║ ╚████║██║ ╚████║███████╗██║  ██║
╚═╝      ╚═════╝ ╚═╝  ╚═╝   ╚═╝       ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝
                                                                                                                                                                                                          
""")

print("\033[31mWarning:\n\nthis is a real scanning tool, and scanning IPs you don't own/have permission to test can be illegal in\nsome places — worth a comment/README disclaimer if you share it publicly.\033[0m")

def scan_port_range():

    open_ports = []
    number_of_ports = 0
    valid_port_range = False
    valid_ip_address = False

    while not valid_ip_address:

        target = input("\nEnter Target IP Address (e.g. 192.168.1.1): ").strip()
        ip_version = is_valid_ip(target)

        if ip_version:
            valid_ip_address = True
        else:
            print(f"\033[31m########### {target} Is Not A Valid IP Address ###########\033[0m\n")

    while not valid_port_range:

        try:
            port_range1 = int(input("\nStart Port: "))
            port_range2 = int(input("End Port: "))

            if 1 <= port_range1 <= 65535 and 1 <= port_range2 <= 65535:

                if port_range1 < port_range2:

                    print(f"\033[31m\nWarning:\nScanning ports {port_range1} to {port_range2} Can Take Up To {((port_range2 - port_range1) // 60)} Minutes And {((port_range2 - port_range1) % 60)} Seconds\033[0m\n")

                    agree = input("Do You Want To Continue? (y/n): ").lower().strip()

                    if agree == "y":

                        for port in range(int(port_range1), int(port_range2) + 1):

                            if ip_version == 4:
                                address_family = socket.AF_INET
                                address = (target, port)

                            elif ip_version == 6:
                                address_family = socket.AF_INET6
                                address = (target, port, 0, 0)

                            sock = socket.socket(address_family, socket.SOCK_STREAM)
                            sock.settimeout(1)

                            result = sock.connect_ex(address)
                                        
                            print(f"\rScanning Port {port}...", end="", flush=True)
                                        
                            if result == 0:
                                open_ports.append(port)
                                number_of_ports += 1
                                print(f"\n\033[32m[+] Port {port} is open\033[0m")
                                        
                            sock.close()
                        
                        print(f"\n\nScanning {target} Completed!")  
                        print(f"Ports {port_range1} to {port_range2} scanned.")
                        print(f"Open port(s): {open_ports}")
                        print(f"\n\033[32mTotal open ports: {number_of_ports}\033[0m\n\n")

                        valid_port_range = True

                else:
                    print(f"\033[31mYou Can't Scan {port_range1} to {port_range2}, First Port Number Should Be Smaller Than Second Port Number.\033[0m")
            else:
                print(invalid_port_entry)

        except ValueError:
            print(invalid_port_entry)

def scan_ports():

    ports = []
    open_ports = []
    number_of_open_ports = 0

    while True:
        target = input("\nEnter Target IP Address (e.g. 192.168.1.1): ").strip()
        ip_version = is_valid_ip(target)

        if ip_version:
            break
        else:
            print(f"\033[31m########## {target} Is Not A Valid IP Address ##########\033[0m\n")

    sys.stdout.write(f"\rPorts: {ports}\033[K")
    sys.stdout.flush()

    while True:
        user_input = input("\nEnter Port Number And Press Enter(or press Enter to finish): ").strip()

        if ports == [] and user_input == "":
            print("\033[31m########## Please Add At Least One Port To Scan ##########\033[0m")
        else:

            sys.stdout.write("\033[2A\033[J")

            if user_input == "":
                break
            try:
                user_port = int(user_input)

                if user_port in ports:
                    print(f"\033[31m########## Port {user_port} Already Added ##########\033[0m")

                elif 1 <= user_port <= 65535:
                    ports.append(user_port)
                else:
                    print(invalid_port_entry)

            except ValueError:
                print(invalid_port_entry)

            # Redraw the ports line
            sys.stdout.write(f"\rPorts: {ports}\033[K")
            sys.stdout.flush()

    print(f"\n\nFinal Ports To Scan: {ports}")

    while True:

        try:
            start_scan = input("Start Scan? (y/n): ").lower().strip()

            if start_scan == "y":

                for port in ports:

                    if ip_version == 4:
                        address_family = socket.AF_INET
                        address = (target, port)
                                    
                    elif ip_version == 6:
                        address_family = socket.AF_INET6
                        address = (target, port, 0, 0)

                    sock = socket.socket(address_family, socket.SOCK_STREAM)
                    sock.settimeout(1)

                    result = sock.connect_ex(address)

                    print(f"\rScanning Port {port}...", end="", flush=True)

                    if result == 0:
                        open_ports.append(port)
                        number_of_open_ports += 1
                        print(f"\n\033[32m[+] Port {port} is open\033[0m")

                    sock.close()

                print(f"\n\nScanning {target} Completed!")  
                print(f"Open port(s): {open_ports}")
                print(f"\n\033[32mTotal open ports: {number_of_open_ports}\033[0m\n\n")
                
                break

            elif start_scan == "n":
                break

            else:
                print("Please type y to confirm start scan or type n to exit.")
            
        except ValueError:
            print("\033[31m########### Please Type y To Confirm Start Scan Or Type n To Exit ###########\033[0m\n")


def is_valid_ip(ip_str):
    try:
        ip = ipaddress.ip_address(ip_str)

        if ip.version == 4:
            return 4
        elif ip.version == 6:
            return 6
    except ValueError:
        return None
    
while select_mode:    
    try:
        mode = int(input("\nSelect Mode:\n1. Scan Port Range\t2. Scan Specific Port(s): "))

        if mode == 1:

            scan_port_range()
            _exit_ = input("Press 'q' to quit or any other key to continue scanning...")

            if _exit_ == "q":
                select_mode = False

        elif mode == 2:

            scan_ports()
            _exit_ = input("Press 'q' to quit or any other key to continue scanning...")

            if _exit_ == "q":
                select_mode = False
        else:
            print("\n\033[31m########### Please Select A Valid Option, 1 Or 2 ###########\033[0m\n")
    except ValueError:
        print("\n\033[31m########### Please Select A Valid Option, 1 Or 2 ###########\033[0m\n")
