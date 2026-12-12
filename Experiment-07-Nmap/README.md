# Experiment 7: Nmap

```text
sudo apt install nmap
nmap --version
```

(Use localhost or the authorized IP provided by the examiner.)

```text
nmap 127.0.0.1
nmap -p 80 127.0.0.1
nmap -p 21,22,80,443 127.0.0.1
nmap -p 1-100 127.0.0.1
nmap -sV 127.0.0.1
sudo nmap -O 127.0.0.1
nmap -sn 127.0.0.1
nmap -sT 127.0.0.1
```
