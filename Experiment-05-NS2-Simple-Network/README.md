# Experiment 5: NS2 Simple Network

```text
sudo apt update
sudo apt install ns2 nam
ns
```

(Type exit at the % prompt.)

```text
nano one.tcl
```

(Paste the TCL program using Ctrl + Shift + V.)

```text
set ns [new Simulator]

set nf [open s1.nam w]
$ns namtrace-all $nf

set nf1 [open s1.tr w]
$ns trace-all $nf1

proc finish {} {
    global ns nf nf1
    $ns flush-trace
    close $nf
    close $nf1
    exec nam s1.nam &
    exit 0
}

set n0 [$ns node]
set n1 [$ns node]

$ns duplex-link $n0 $n1 1Mb 10ms DropTail
$ns color 1 Blue

set tcp [new Agent/TCP]
$ns attach-agent $n0 $tcp
$tcp set fid_ 1
$tcp set class_ 1

set cbr0 [new Application/Traffic/CBR]
$cbr0 set packetSize_ 500
$cbr0 set interval_ 0.005
$cbr0 attach-agent $tcp

set sink0 [new Agent/TCPSink]
$ns attach-agent $n1 $sink0
$sink0 set fid_ 1

$ns connect $tcp $sink0

$ns at 0.5 "$cbr0 start"
$ns at 4.5 "$cbr0 stop"
$ns at 5.0 "finish"

$ns run
```

(Save: Ctrl + O > Enter > Ctrl + X.)

```text
ns one.tcl
nam s1.nam
```

(Click Play in NAM.)

Verification

```text
ls -lh s1.nam s1.tr
cat s1.tr
```

(Your NS2 simulation is working, but NAM's graphical issue on your laptop remains unresolved.)
