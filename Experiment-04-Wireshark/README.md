# Experiment 4: Wireshark

```text
sudo apt install wireshark
wireshark
```

(Double-click eth0 and start capturing. Open another terminal.)

```text
ping -c 4 google.com
nslookup google.com
curl http://example.com
```

(Return to Wireshark and stop capturing.)

Display filters (Enter individually in the display filter bar.)

```text
icmp
dns
tcp
udp
http
arp
ip.addr == 192.168.1.10
tcp.port == 80
tcp.flags.syn == 1
```

(Replace the example IP with your actual IP. Select packets and observe IP, MAC, port numbers and packet length. Identify SYN > SYN-ACK > ACK. Save using Ctrl + S.)
