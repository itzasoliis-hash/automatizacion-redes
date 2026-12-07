import getpass
import telnetlib

HOST = "192.168.42.70"
user = input("Usuario Telnet: ")
password = getpass.getpass("Contraseña Telnet: ")

tn = telnetlib.Telnet(HOST)
tn.read_until(b"Username: ")
tn.write(user.encode('ascii') + b"\n")
tn.read_until(b"Password: ")
tn.write(password.encode('ascii') + b"\n")

tn.write(b"enable\n")
tn.write(b"cisco\n")
tn.write(b"configure terminal\n")
tn.write(b"hostname R1-LAN\n")
tn.write(b"interface gi0/1\n")
tn.write(b"description Gateway Red LAN\n")
tn.write(b"ip address 192.168.10.1 255.255.255.0\n")
tn.write(b"no shutdown\n")
tn.write(b"end\n")
tn.write(b"show running-config interface gi0/1\n")
tn.write(b"ping 192.168.10.10\n")
tn.write(b"write memory\n")
tn.write(b"exit\n")

print(tn.read_all().decode('ascii'))