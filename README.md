# Network Automation Lab
This project automates the configuration and verification of a 4-node Cisco network topology using Python and Netmiko.

## Features
- **Automated Provisioning:** Pushes interface configurations and IP addressing to all nodes.
- **Dynamic Routing:** Configures OSPF to enable autonomous path discovery and routing.
- **Verification Pipeline:** Automated scripts to confirm link status, OSPF neighbor adjacencies, and learned routes.

## Technologies Used
- **GNS3** (Network Simulation)
- **Python 3**
- **Netmiko** (Library for multi-vendor network automation)

## How to run
1. Ensure GNS3 is running with the specified port mappings (5000-5003).
2. Run `network_config.py` to deploy the baseline configuration.
3. Run `discovery.py` to verify network health and routing stability.
