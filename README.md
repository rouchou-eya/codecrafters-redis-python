[![progress-banner](https://backend.codecrafters.io/progress/redis/c66a759d-7cc1-4964-8610-dfa8129de8f5)](https://app.codecrafters.io/users/rouchou-eya?r=2qF)

This is a starting point for Python solutions to the
["Build Your Own Redis" Challenge](https://codecrafters.io/challenges/redis).

In this challenge, you'll build a toy Redis clone that's capable of handling
basic commands like `PING`, `SET` and `GET`. Along the way we'll learn about
event loops, the Redis protocol and more.



# Build Your Own Redis (Python)

A multithreaded, in-memory key-value server built from scratch in Python over raw TCP sockets, implementing the Redis Serialization Protocol (RESP).

---

## I. System Architecture
Unlike **SQLite** (which opens/closes a local file per query), Redis keeps a **persistent TCP connection** open to avoid repeated network handshakes:

* **Transport Layer (OS Sockets):** Reserves port `6379` to maintain an ordered byte stream with each client.
* **Application Layer (RESP Parser):** Decodes raw bytes (`\r\n` frames), executes commands, and encodes replies back.

---

## II. Concurrency Model
* **`main()` (Dispatcher):** Loops on `server_socket.accept()` without blocking on client logic.
* **`threading.Thread`:** Spawns a dedicated worker thread (`handle_client`) per connection so multiple clients run concurrently.

---

## III. Supported Commands

| Command | Example | RESP Wire Format | Reply Type | Response |
| :--- | :--- | :--- | :--- | :--- |
| **`PING`** | `PING` | `*1\r\n$4\r\nPING\r\n` | Simple String (`+`) | `+PONG\r\n` |
| **`ECHO`** | `ECHO hey` | `*2\r\n$4\r\nECHO\r\n$3\r\nhey\r\n` | Bulk String (`$`) | `$3\r\nhey\r\n` |
| **`SET`** | `SET foo bar` | `*3\r\n$3\r\nSET\r\n$3\r\nfoo\r\n$3\r\nbar\r\n` | Simple String (`+`) | `+OK\r\n` |
| **`GET`** | `GET foo` | `*2\r\n$3\r\nGET\r\n$3\r\nfoo\r\n` | Bulk String (`$`) / Null | `$3\r\nbar\r\n` or `$-1\r\n` |

---

## IV. Storage Engine & Complexity
* **O(1) Lookup & Storage:** Uses an in-memory Python `dict` (hash table) for constant **O(1)** average read/write complexity.

