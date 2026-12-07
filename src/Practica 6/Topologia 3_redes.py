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
tn.write(b"hostname R1-INTERCONEXION\n")

tn.write(b"interface gi0/1\n")
tn.write(b"description Segmento LAN 1\n")
tn.write(b"ip address 172.16.1.1 255.255.255.0\n")
tn.write(b"no shutdown\n")
tn.write(b"exit\n")

tn.write(b"interface gi0/2\n")
tn.write(b"description Segmento LAN 2\n")
tn.write(b"ip address 172.16.2.1 255.255.255.0\n")
tn.write(b"no shutdown\n")
tn.write(b"end\n")

tn.write(b"show ip interface brief\n")
tn.write(b"show ip route connected\n")
tn.write(b"write memory\n")
tn.write(b"exit\n")

print(tn.read_all().decode('ascii'))