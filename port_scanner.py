#!/bin/python3

import socket
import sys

port, port_range = None, None

def connection_display(hostname, port, result):
	if (result == 0):
		print(f"Successful Connection to {hostname}:{port}\n")
	else:
		print(f"{hostname}:{port}, does not exist.\n")

print("="*100)
print("Welcome to Basic Port scanner")
print("="*100)

if (len(sys.argv) < 3):
	print("Error use this syntax: ./port_scanner.py <ip> <port or port_range e.g. 8080,9090>")
elif (len(sys.argv) == 1):
	print("Error use this syntax: ./port_scanner.py <ip> <port or port_range e.g. 8080,9090>")
else:
	hostname = socket.gethostbyname(sys.argv[1])
	if (len(str(sys.argv[2]).split(",")) > 1):
		port_range = str(sys.argv[2]).split(",")
	else:
		port = int(sys.argv[2])
	
	
	try:
		s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
		socket.setdefaulttimeout(1)
		if (port == None):
			for port_value in range(int(port_range[0]),int(port_range[1])+1):
				result = s.connect_ex((hostname, port_value))
				connection_display(hostname, port_value, result)
				
		else:
			result = s.connect_ex((hostname, port))
			connection_display(hostname, port, result)
			
			
		s.close()
		
	except KeyboardInterrupt:
		print("Forcefully shutdown")
		sys.exit()
			
	except socket.error:
		print("An error occurred shutting down")
		sys.exit()
		
		
			
