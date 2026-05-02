from socket import * #This imports the necessary library for network communication using Python's socket module.
import sys 

serverSocket = socket(AF_INET, SOCK_STREAM) #This line initializes the TCP socket object.
#AF_INET : it tell python to use IPv4 address family.
#SOCK_STREAM : it specifies the server use TCP(Transmission Control Protocol).

serverPort = 6789 # Assigns a specific port number for the server to listen on.

serverSocket.bind(("",serverPort)) # This binds the socket to the server's address and the specified port so it can receive incoming data.

serverSocket.listen(1) # This command instructs the server to wait and "listen" for a connection attempt from a client.

print(f"The server is ready to receive onport: {serverPort}")

while 1:
    print('Ready to serve ....')
    connectionSocket, addr = serverSocket.accept() #This line causes the program to pause and wait for a client to connect.
    #When browser connect , the three way handshake happen and a new connection established to the specific client "connectionSocket" and serverScoket become free for the other clients
    try:
        message = connectionSocket.recv(1024).decode() #This receives the raw HTTP request data sent by the browser.
        if not message:
            continue
        filename = message.split()[1] #This code parses the HTTP GET request (e.g., GET /hello.html HTTP/1.1) by splitting the string and grabbing the second element, which is the requested file path.
        f = open(filename[1:]) #Because the extracted path usually begins with a forward slash (/), this slice operation ([1:]) removes that first character so the server can locate the file in its local directory.
        outputdata = f.read()

        connectionSocket.send("HTTP/1.1 200 OK\r\n".encode())#This sends the mandatory Status Line to the browser, indicating the request was successful.
        connectionSocket.send("Content-Type: text/html\r\n".encode())
        #This sends a blank line, which acts as a Header Gap. 
        # This is crucial because it signals to the browser that the metadata (headers) is finished and the actual file data is about to begin.
        connectionSocket.send("\r\n".encode())

        for i in range (0,len(outputdata)):
            connectionSocket.send(outputdata[i].encode())#This transmits the actual content of the requested file (the HTML) over the TCP connection

        connectionSocket.send("\r\n".encode())
        connectionSocket.close()
        print(f"Successfully served : {filename}")

    except IOError:#This block catches errors if the server attempts to open a file that does not exist in its directory.
        connectionSocket.send("HTTP/1.1 200 OK\r\n".encode())
        connectionSocket.send("Content-Type: text/html\r\n".encode())
        connectionSocket.send("\r\n".encode())
        connectionSocket.send("<html><body><h1>404 Not Found </h1></body></html>".encode())#In the event of an error, the server sends a specific 404 error message so the browser knows the requested resource was not found.

        connectionSocket.close()#This terminates the connection with the current client after the response has been sent.
        print(f"404 Error : File {filename} not found")

serverSocket.close()
sys.exit()