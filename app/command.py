import time
from app.resp import *

store={}

def command_set(key, value, option=None, duration=None):
    expires_at = None
    if option == "PX" and duration is not None:
        expires_at = (time.time() * 1000) + duration
    elif option == "EX" and duration is not None:
        expires_at = (time.time() * 1000) + (duration * 1000)

    store[key]= (value, expires_at)
    return to_simple_string("OK")

def command_get(key):
    if key not in store:
        return b"$-1\r\n"

    value, expires_at = store[key]
    if expires_at is not None and (time.time() * 1000) >= expires_at:
        del store[key]
        return b"$-1\r\n"
  
    return to_bulk_string(value)


def command_rpush(key, value):
    if key not in store:
        store[key] = ([], None)
    lst, expires_at = store[key]
    lst.append(value)
    store[key] = (lst, expires_at)
    return to_integer(len(lst))


def handle_command(data):
    parts = data.decode("utf-8").split("\r\n")
    command = parts[2].upper()

    if command == "PING":
        return b"+PONG\r\n"
    elif command == "ECHO":
        return to_bulk_string(parts[4])
    elif command == "SET":
        option = parts[8].upper() if len(parts) > 10 else None
        duration = int(parts[10]) if len(parts) > 10 else None
        return command_set(parts[4], parts[6], option, duration)
    elif command == "GET":
        return command_get(parts[4])
    elif command == "RPUSH":
        return command_rpush(parts[4], parts[6])
    else:
        return b"-ERR unknown command\r\n"
