import socket  # noqa: F401
import threading
store={}

def to_simple_string(text):
    return f"+{text}\r\n".encode("utf-8")
def to_bulk_string(text):
    return f"${len(text)}\r\n{text}\r\n".encode("utf-8")

def command_set(key, value):
    store[key]= value
    return to_simple_string("OK")

def command_get(key):
    if key in store:
        return to_bulk_string(store[key])
    else:
        return b"$-1\r\n"


def handle_client(connection):
    while True:
        data =  connection.recv(1024)
        if not data:
             break
        response= handle_command(data)
        connection.sendall(response)
        
    connection.close()


def handle_command(data):
    parts= data.decode("utf-8").split("\r\n")
    command =parts[2].upper()
    if command =="PING":
        return b"+PONG\r\n"
    elif command=="ECHO":
        return to_bulk_string(parts[4])
    elif command=="SET":
        key = parts[4]
        value = parts[6]
        return command_set(key, value)
    elif command=="GET":
        key = parts[4]
        return command_get(key)
    else:
        return b"-ERR unknown command\r\n"

    
def main():

    server_socket = socket.create_server(("localhost", 6379), reuse_port=True)
    while True:
        connection, _ = server_socket.accept()
        thread= threading.Thread (target= handle_client, args=(connection,))
        thread.start()

        

  
if __name__ == "__main__":
    main()
