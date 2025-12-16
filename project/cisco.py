cmd = input("Router> ")

if cmd == "user":
    print("Enter username:")

elif cmd == "username":
    print("Enter username and password format: username <name> password <pass>")
    name = input("username: ")
    passwd = input("password: ")
    print(f"Username {name} with password {passwd} configured.")

elif cmd == "enable":
    print("Entering privileged EXEC mode...") 
    print("Router#")

elif cmd == "conf t":
    print("Enter configuration commands, one per line.")
    print("Router(config)#")

elif cmd == "interface":
    print("Entering interface mode...")
    print("Router(config-if)#")

elif cmd == "no shutdown":
    print("Interface GigabitEthernet0/0 enabled")

elif cmd == "shutdown":
    print("Interface GigabitEthernet0/0 disabled")

elif cmd == "ip address":
    print("Format: ip address <IP> <Subnet>")

elif cmd == "show ip":
    print("Displaying IP configuration...")

elif cmd == "show run":
    print("Displaying running configuration...")

elif cmd == "exit":
    print("Exiting...")

else:
    print("Unknown command")
