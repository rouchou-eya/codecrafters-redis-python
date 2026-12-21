import socket  # noqa: F401
import threading
from app.commands import handle_command
from app.resp import *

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
        option = parts[8].upper() if len(parts) > 10 else None
        duration = int(parts[10]) if len(parts) > 10 else None
        return command_set(parts[4], parts[6], option, duration)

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
