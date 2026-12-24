# Port scanner

A small TCP port scanner in Python, using only the standard library. It tries to connect to each port and reports the ones that accept.

```bash
python3 scanner.py 192.168.56.10              # ports 50-84
python3 scanner.py 192.168.56.10 -p 1-1024    # a range
python3 scanner.py 192.168.56.10 -p 443 -t 3  # one port, 3 second timeout
```

It checks one port at a time, so large ranges are slow. A port behind a firewall that drops traffic looks the same as a closed one. For real assessments, use Nmap.

Only scan machines you own or have permission to test.
