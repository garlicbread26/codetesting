from netmiko import ConnectHandler

IP_ADDRESS = "192.168.221.129"

routers = [
    {
        "device_type": "cisco_ios_telnet", "host": IP_ADDRESS, "port": 5000, "name": "R1-AUTO",
        "commands": [
            "interface FastEthernet1/0", "ip address 10.10.10.1 255.255.255.252", "no shutdown",
            "interface FastEthernet0/0", "ip address 13.13.13.2 255.255.255.252", "no shutdown",
            "router ospf 1", "network 10.10.10.0 0.0.0.3 area 0", "network 13.13.13.0 0.0.0.3 area 0"
        ]
    },
    {
        "device_type": "cisco_ios_telnet", "host": IP_ADDRESS, "port": 5001, "name": "R2-AUTO",
        "commands": [
            "interface FastEthernet0/0", "ip address 10.10.10.2 255.255.255.252", "no shutdown",
            "interface FastEthernet1/0", "ip address 11.11.11.1 255.255.255.252", "no shutdown",
            "router ospf 1", "network 10.10.10.0 0.0.0.3 area 0", "network 11.11.11.0 0.0.0.3 area 0"
        ]
    },
    {
        "device_type": "cisco_ios_telnet", "host": IP_ADDRESS, "port": 5002, "name": "R3-AUTO",
        "commands": [
            "interface FastEthernet1/0", "ip address 11.11.11.2 255.255.255.252", "no shutdown",
            "interface FastEthernet0/0", "ip address 12.12.12.1 255.255.255.252", "no shutdown",
            "router ospf 1", "network 11.11.11.0 0.0.0.3 area 0", "network 12.12.12.0 0.0.0.3 area 0"
        ]
    },
    {
        "device_type": "cisco_ios_telnet", "host": IP_ADDRESS, "port": 5003, "name": "R4-AUTO",
        "commands": [
            "interface FastEthernet1/0", "ip address 12.12.12.2 255.255.255.252", "no shutdown",
            "interface FastEthernet0/0", "ip address 13.13.13.1 255.255.255.252", "no shutdown",
            "router ospf 1", "network 12.12.12.0 0.0.0.3 area 0", "network 13.13.13.0 0.0.0.3 area 0"
        ]
    }
]

for router in routers:
    print(f"Configuring {router['name']}...")
    try:
        # Added fast_cli=False to prevent "Pattern not detected" errors
        conn = ConnectHandler(device_type=router['device_type'], host=router['host'], 
                              port=router['port'], fast_cli=False)
        conn.send_config_set(router['commands'])
        conn.send_command("write memory")
        print(f"Successfully configured {router['name']}")
        conn.disconnect()
    except Exception as e:
        print(f"Error on {router['name']}: {e}")