# TCP Chat

A group chat over TCP sockets, written in Python for a networks course. The server handles each client in its own thread, and the client has a Tkinter window.

## Run it

It needs Python 3 only, no extra packages.

```bash
python server.py
python client.py    # run it again for each extra user
```

By default everything runs on `127.0.0.1:12345`. To chat across machines, set `CHAT_HOST` (and `CHAT_PORT` if needed) on the server and on each client.

Messages are not encrypted, so use it on a trusted network.
