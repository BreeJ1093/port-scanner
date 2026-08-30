import socket, concurrent.futures


def scan_tcp_port(target_ip, target_port):
    my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    my_socket.settimeout(1)

    result = my_socket.connect_ex((target_ip, target_port))

    if result == 0:
        print(f" TCP Port {target_port} is open!")

        try:
            banner = my_socket.recv(1024)
            decoded_banner = banner.decode()
            if decoded_banner:
                print(f"Banner: {decoded_banner}")
        except TimeoutError:
            print("Banner: No banner received (Timeout)")

        
    else:
        print(f"TCP Port {target_port} is closed!")


        

    my_socket.close()


def scan_udp_port(target_ip, target_port):
    my_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)


    my_socket.settimeout(1)

    try:
        my_socket.sendto(b'', (target_ip, target_port))

        data, addr = my_socket.recvfrom(1024)
        print(f"UDP Port {target_port} is open!")

    except TimeoutError:
        print(f"UDP Port {target_port} is closed!")

    my_socket.close()

    

while True:
    target_address = input("Enter the IP address you want to scan: ")
    
    try:
        socket.inet_aton(target_address)
        break 
        
    except OSError:
        print("IP Address invalid")



while True:
    scan_choice = int(input("Type 1 to scan a single port, or type 2 to scan a list of common ports: "))

    if scan_choice == 1:
        single_port = int(input("Enter a port number to scan: "))
        scan_tcp_port(target_address, single_port)
        scan_udp_port(target_address, single_port)
        break 

    elif scan_choice == 2:
        common_ports = {
            20: "FTP-Data",
            21: "FTP-Control",
            22: "SSH",
            23: "Telnet",
            25: "SMTP",
            53: "DNS",
            80: "HTTP",
            110: "POP3",
            143: "IMAP",
            443: "HTTPS",
            3389: "RDP"
        }
        with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
            for port in common_ports:
                executor.submit(scan_tcp_port, target_address, port)
                executor.submit(scan_udp_port, target_address, port)
        break 

    else:
        print("Please enter 1 or 2")