# import socket module
from socket import *
# In order to terminate the program
import sys


def webServer(port=13331):
    serverSocket = socket(AF_INET, SOCK_STREAM)

    serverSocket.bind(("", port))

    # Fill in start
    serverSocket.listen(1)
    # Fill in end

    while True:
        # Establish the connection
        print('Ready to serve...')

        # Fill in start - are you accepting connections?
        connectionSocket, addr = serverSocket.accept()
        # Fill in end

        try:
            # Fill in start - a client is sending you a message
            message = connectionSocket.recv(4096).decode("utf-8", errors="ignore")
            # Fill in end

            filename = message.split()[1]

            # opens the client requested file
            # Fill in start / end
            f = open(filename[1:], "rb")
            # Fill in end

        
            # Fill in start
            outputdata = b"HTTP/1.1 200 OK\r\n"
            outputdata += b"Server: SimplePythonServer/1.0\r\n"
            outputdata += b"Connection: close\r\n"
            # Fill in end

            # Content-Type header 
            outputdata += b"Content-Type: text/html; charset=UTF-8\r\n"

            # Note: headers must end with a blank line
            # Fill in start
            outputdata += b"\r\n"
            # Fill in end

            # Append HTML file contents
            for line in f:
                # Fill in start
                outputdata += line
                # Fill in end

            # Send everything in one send
            # Fill in start
            connectionSocket.sendall(outputdata)
            # Fill in end

            connectionSocket.close()

        except Exception as e:
             #404

            # Fill in start
            outputdata = b"HTTP/1.1 404 Not Found\r\n"
            outputdata += b"Server: SimplePythonServer/1.0\r\n"
            outputdata += b"Connection: close\r\n"
            outputdata += b"Content-Type: text/html; charset=UTF-8\r\n"
            outputdata += b"\r\n"
            outputdata += b"<html><head><title>404 Not Found</title></head>"
            outputdata += b"<body><h1>404 Not Found</h1></body></html>"
            # Fill in end

            # Fill in start
            connectionSocket.sendall(outputdata)
            # Fill in end

            # Close client socket
            # Fill in start
            connectionSocket.close()
            # Fill in end


if __name__ == "__main__":
    webServer(13331)
