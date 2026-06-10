from netmiko import ConnectHandler

IP_ADDRESS = "192.168.221.129"
ports = [5000, 5001, 5002, 5003]

for port in ports:
    print(f"\n{'='*20} DISCOVERY FOR PORT {port} {'='*20}")
    try:
        conn = ConnectHandler(device_type="cisco_ios_telnet", host=IP_ADDRESS, port=port, fast_cli=False)
        
        # 1. Check Interface IPs
        print("\n[Interface IP Status]")
        print(conn.send_command("show ip interface brief | exclude unassigned"))
        
        # 2. Verify OSPF Neighbors (Should show 'FULL' state)
        print("\n[OSPF Neighbors]")
        print(conn.send_command("show ip ospf neighbor"))
        
        # 3. Verify Learned Routes (Should show 'O' routes)
        print("\n[OSPF Learned Routes]")
        print(conn.send_command("show ip route ospf"))
        
        conn.disconnect()
    except Exception as e:
        print(f"Error on port {port}: {e}")