# UDP Ping Client

from socket import *
import time

# Server address and port
serverName = "localhost"
serverPort = 12000

# Create UDP socket
clientSocket = socket(AF_INET, SOCK_DGRAM)

# Set timeout to 1 second
clientSocket.settimeout(1)

# Send 10 ping messages
for sequence in range(1, 11):

    # Record send time
    sendTime = time.time()

    # Create ping message
    message = f"Ping {sequence} {sendTime}"

    try:
        # Send message to server
        clientSocket.sendto(message.encode(), (serverName, serverPort))

        # Receive response
        data, server = clientSocket.recvfrom(1024)

        # Record receive time
        receiveTime = time.time()

        # Calculate RTT
        rtt = receiveTime - sendTime

        # Print response and RTT
        print("Reply from server:", data.decode())
        print("RTT:", round(rtt, 4), "seconds\n")

    except timeout:
        # If no response within 1 second
        print("Request timed out\n")

# Close socket
clientSocket.close()