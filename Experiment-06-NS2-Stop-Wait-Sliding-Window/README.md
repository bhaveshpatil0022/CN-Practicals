# Experiment 6: NS2 - Stop and Wait / Sliding Window

(Create the TCL file.)

```text
nano window.tcl
```

(Paste the following program using Ctrl + Shift + V.)

```text
set ns [new Simulator]

set nf [open window.nam w]
$ns namtrace-all $nf

set tf [open window.tr w]
$ns trace-all $tf

proc finish {} {
    global ns nf tf
    $ns flush-trace
    close $nf
    close $tf
    exec nam window.nam &
    exit 0
}

set n0 [$ns node]
set n1 [$ns node]

$ns duplex-link $n0 $n1 1Mb 100ms DropTail

set tcp [new Agent/TCP]
$ns attach-agent $n0 $tcp
$tcp set window_ 1
$tcp set packetSize_ 500

set sink [new Agent/TCPSink]
$ns attach-agent $n1 $sink

$ns connect $tcp $sink

set ftp [new Application/FTP]
$ftp attach-agent $tcp

$ns at 0.5 "$ftp start"
$ns at 4.5 "$ftp stop"
$ns at 5.0 "finish"

$ns run
```

(Save: Ctrl + O, Enter, Ctrl + X. Execute Stop and Wait.)

```text
ns window.tcl
nam window.nam
```

(Click Play in NAM. Observe one packet followed by an acknowledgement. To demonstrate Sliding Window, reopen the file.)

```text
nano window.tcl
```

(Change the window size from 1 to 4.)

```text
$tcp set window_ 4
```

(Save and exit. Execute Sliding Window.)

```text
ns window.tcl
nam window.nam
```

(Observe multiple outstanding packets; actual number depends on TCP congestion control. Running again overwrites the trace files.)

Verification

```text
ls -lh window.nam window.tr
head -20 window.tr
```

(This is a simplified TCP window demonstration, not a standalone Stop and Wait or Go-Back-N ARQ implementation. The script has not been executed here; NAM on WSL remains unresolved. The original repository's two.tcl and three.tcl use window size 8000; the exact NS2_2.pdf requirements are unverified.)
