import socket  # noqa: F401
import threading

def to_bulk_string(text):
    return f"${len(text)}\r\n{text}\r\n".encode("utf-8")


def handle_client(connection):
    while True:
        data =  connection.recv(1024)
        if not data:
             break
        response= handle_command(data_)
        connection.sendall(response)
        
    connection.close()


def handle_command(data_):
    parts= data.decode("utf-8").split("\r\n")
    command=parts[2].upper()
    if command =="PING":
        return b"+PONG\r\n"
    elif command=="ECHO":
        return to_bulk_string(parts[4])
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
