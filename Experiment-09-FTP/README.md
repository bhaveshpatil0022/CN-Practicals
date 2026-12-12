# Experiment 9: FTP

Server computer

```text
sudo apt update
sudo apt install vsftpd ftp
sudo nano /etc/vsftpd.conf
```

(Find and enable these two lines by removing #.)

```text
local_enable=YES
write_enable=YES
```

(Save and exit.)

```text
sudo systemctl restart vsftpd
ss -tln | grep ':21'
hostname -I
```

Client computer

```text
sudo apt install ftp
ping -c 4 192.168.1.10
echo "hello from client" > hello.txt
ftp 192.168.1.10
```

(Replace IP with actual server IP. Enter server username and password.)

```text
pwd
ls
!ls
put hello.txt
ls
get hello.txt back.txt
mkdir backup
delete hello.txt
bye
```

Verification

```text
cat back.txt
```

(If performing on a single computer, use ftp localhost. Use only an isolated lab network.)
