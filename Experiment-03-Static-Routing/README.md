# Experiment 3: Static Routing

(Add 2 routers 1941, 2 switches 2960 and 4 PCs. Use straight-through cables for PC-Switch and Switch-Router connections, and a crossover cable between routers.)

PC configuration (Desktop > IP Configuration > Static.)

```text
PC      IP address             Subnet mask             Gateway
PC0     192.168.1.2            255.255.255.0           192.168.1.1
PC1     192.168.1.3            255.255.255.0           192.168.1.1
PC3     192.168.2.2            255.255.255.0           192.168.2.1
PC4     192.168.2.3            255.255.255.0           192.168.2.1
```

Router0 CLI

```text
enable
configure terminal
interface g0/0
ip address 192.168.1.1 255.255.255.0
no shutdown
exit
interface g0/1
ip address 10.0.0.1 255.255.255.252
no shutdown
exit
ip route 192.168.2.0 255.255.255.0 10.0.0.2
end
write memory
```

Router1 CLI

```text
enable
configure terminal
interface g0/0
ip address 192.168.2.1 255.255.255.0
no shutdown
exit
interface g0/1
ip address 10.0.0.2 255.255.255.252
no shutdown
exit
ip route 192.168.1.0 255.255.255.0 10.0.0.1
end
write memory
```

(Assuming g0/0 connects to the switch and g0/1 connects to the other router.)

Verification on routers

```text
show ip interface brief
show ip route
```

PC0 > Command Prompt

```text
ping 192.168.1.3
ping 192.168.2.2
ping 192.168.2.3
```

(Repeat ping if initial packets time out. Save the .pkt file.)
