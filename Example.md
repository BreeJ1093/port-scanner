## Example Output 🖥️
Here is what a standard scan looks like when running the tool against a target:

```text
$ python3 port_scanner.py

Enter target IP address: 45.33.32.156
Select scan type:
1. Single Port
2. Common Ports
Choice: 2

TCP Port 22 is open!
Banner: SSH-2.0-OpenSSH_8.2p1 Ubuntu-4ubuntu0.5
TCP Port 80 is open!
Banner: HTTP/1.1 400 Bad Request
TCP Port 443 is open!
Banner: No banner received (Timeout)

