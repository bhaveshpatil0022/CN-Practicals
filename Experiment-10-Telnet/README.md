# Experiment 10: Telnet

Server computer

```text
sudo apt update
sudo apt install telnetd telnet
sudo systemctl enable --now inetutils-inetd
ss -tln | grep ':23'
hostname -I
```

Client computer

```text
sudo apt install telnet
ping -c 4 192.168.1.10
telnet 192.168.1.10
```

(Replace IP with actual server IP. Enter server username and password.)

```text
hostname
hostname -I
pwd
touch fromtelnet.txt
echo "created via telnet" > fromtelnet.txt
ls -l
cat fromtelnet.txt
mkdir test
exit
```

Verification on server (Log in as the same user used during Telnet.)

```text
ls -l ~ | grep fromtelnet
cat ~/fromtelnet.txt
```

(If performing on a single computer, use telnet localhost. Perform FTP and Telnet only on an isolated lab network. The Telnet service name may vary with Ubuntu versions.)
