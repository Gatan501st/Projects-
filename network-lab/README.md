# Campus network lab

A three-site campus network built in Cisco Packet Tracer: four computer labs, two admin offices and a server room.

![Packet Tracer topology with three routers linking the labs, the server room and the admin offices](topology.png)

## Layout

| Site | Network | What's there |
|---|---|---|
| Labs 1 to 4 | 192.168.4.x | 16 PCs, 4 access switches, 2 multilayer switches, DHCP server (192.168.4.2) |
| Admin 1 and 2 | 192.168.3.x | 4 PCs, 2 access switches, 1 multilayer switch, DHCP server (192.168.3.2) |
| Server room | 192.168.6.x | 2 DNS servers (192.168.6.2 and 192.168.6.3), 1 multilayer switch |
| Router links | 192.168.1.x and 192.168.2.x | Serial links from the labs and admin routers to the central router |

**Devices:** 3 × Cisco 2811 routers, 4 × 3560 multilayer switches, 6 × 2950 access switches, 4 servers and 20 PCs.

## Design points

- **Redundant uplinks:** each lab switch connects to both multilayer switches, so a lab stays connected if one uplink fails. Spanning Tree blocks the spare links to prevent loops (the orange dots in the diagram).
- **DHCP for each user site:** the labs and the admin offices each have their own server.
- **Separate server room:** DNS sits on its own network behind the central router.

## Open it

Open `campus-network.pkt` in [Cisco Packet Tracer](https://www.netacad.com/cisco-packet-tracer).
