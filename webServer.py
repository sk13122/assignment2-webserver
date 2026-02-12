# import socket module
from socket import *
# In order to terminate the program
import sys


def webServer(port=13331):
  serverSocket = socket(AF_INET, SOCK_STREAM)
  
  #Prepare a server socket
  serverSocket.bind(("", port))
  
  #Fill in start
  serverSocket.listen(1)
  #Fill in end

  while True:
    #Establish the connection
    
    print('Ready to serve...')
    connectionSocket, addr = serverSocket.accept()  #Fill in start -are you accepting connections?     #Fill in end
    
    try:
      message = connectionSocket.recv(1024).decode()   #Fill in start -a client is sending you a message   #Fill in end 
      filename = message.split()[1]
      
      #opens the client requested file.
      f = open(filename[1:], 'rb')     #fill in start              #fill in end   
      
      #This variable can store the headers you want to send for any valid or invalid request.
      #Fill in start 
      status_line = b"HTTP/1.1 200 OK\r\n"
      server_header = b"Server: MyPythonServer\r\n"
      outputdata = b"Content-Type: text/html; charset=UTF-8\r\n"
      outputdata += b"Connection: close\r\n"
      outputdata += b"\r\n"   # blank line ends headers
      #Fill in end
               
      for i in f: #for line in file
        #Fill in start - append your html file contents 
        outputdata += i
        #Fill in end 
        
      #Send everything as one send command
      # Fill in start
      response = status_line + server_header + outputdata
      connectionSocket.sendall(response)
      # Fill in end
        
      connectionSocket.close() #closing the connection socket
      
    except Exception as e:
      # Send response message for invalid request (404)
      #Fill in start
      body = b"<html><body><h1>404 Not Found</h1></body></html>"
      status_line = b"HTTP/1.1 404 Not Found\r\n"
      server_header = b"Server: MyPythonServer\r\n"
      headers = b"Content-Type: text/html; charset=UTF-8\r\n"
      headers += b"Connection: close\r\n"
      headers += b"\r\n"
      response = status_line + server_header + headers + body
      connectionSocket.sendall(response)
      #Fill in end

      #Close client socket
      #Fill in start
      connectionSocket.close()
      #Fill in end

if __name__ == "__main__":
  webServer(13331)
