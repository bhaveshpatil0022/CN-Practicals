# Experiment 2: Networking Commands

(Open Ubuntu terminal and execute individually.)

```text
ifconfig
ip addr
ping -c 4 google.com
traceroute google.com
netstat -tuln
nslookup google.com
arp -a
route -n
hostname
hostname -I
dig google.com
whois google.com
```

(If commands are not installed.)

```text
sudo apt update
sudo apt install net-tools traceroute dnsutils whois iputils-ping
```

(RARP has no standard command on modern Ubuntu; it is an obsolete protocol.)
