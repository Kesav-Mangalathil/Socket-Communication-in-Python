"""
Computer Networks Socket Programming Lab
----------------------------------------
Author: Kesav Mangalathil
Objective:
    Demonstrate socket-based communication in Python:
        Part A - Intra-process communication using threads.
        Part B - Inter-process communication using TCP sockets (localhost).
"""

import socket
import threading
import multiprocessing
import time

# ================================================================
# Part A: Intra-Process Communication (Using Threads)
# ================================================================

def partA_intra_process():
    print("\n=== Part A: Intra-Process Communication (Threads) ===")

    # It is used to Create a pair of connected sockets 
    parent_sock, child_sock = socket.socketpair()

    def thread_sender(sock):
        '''            
        Here Thread A sends a message through its socket.
         It sends a predefined message through its socket endpoint to the reciever thread
    
        '''

        try:
            msg = "Hello from Thread A"
            print("[Thread A] Sending:", msg)
            sock.sendall(msg.encode('utf-8'))
        except Exception as e:
            print("[Thread A] Error:", e)
        finally:
            sock.close()

    def thread_receiver(sock):
        """  
        Here Thread B receives and prints a message.
        This thread waits for incoming data and displays the recieved when it arrives. 

        """
        try:
            data = sock.recv(1024)
            print("[Thread B] Received:", data.decode('utf-8'))
        except Exception as e:
            print("[Thread B] Error:", e)
        finally:
            sock.close()

    # To Create threads
    t1 = threading.Thread(target=thread_sender, args=(parent_sock,))
    t2 = threading.Thread(target=thread_receiver, args=(child_sock,))

    # To Start threads
    t1.start()
    t2.start()

    # To Wait for both to finish
    t1.join()
    t2.join()

    print("Part A completed successfully!\n")


# ================================================================
# Part B: Inter-Process Communication on Localhost
# ================================================================

def tcp_server():
    """TCP Server: listens for connection and receives a message."""
    host = '127.0.0.1'
    port = 65432

    #This creates a TCP socket using IPv4 (AF_INET) and TCP (SOCK_STREAM)


    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_sock:
        try:

            #This Binds the socket to the specified host and port

            server_sock.bind((host, port))

            #This Enables the server to accept incoming connections 

            server_sock.listen()
            print(f"[Server] Listening on {host}:{port}...")

            # It is used to accept() blocks until a client connects

            conn, addr = server_sock.accept()

            # We have use 'with' to ensure proper closure of client connection

            with conn:
                print(f"[Server] Connected by {addr}")
                data = conn.recv(1024)
                if data:
                    print("[Server] Received:", data.decode('utf-8'))
        except Exception as e:
            print("[Server] Error:", e)

            #It can receive up to 1024 bytes of data from the client

        finally:
            print("[Server] Shutting down.")


def tcp_client():
    """TCP Client: connects to the server and sends a message."""

    # To host and port must match the server

    host = '127.0.0.1'
    port = 65432

    # Delay to ensure server is ready
    time.sleep(1)

    # To create a TCP socket

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_sock:
        try:

            # To establish connection to the server

            client_sock.connect((host, port))

            # To prepare and send a message to the server

            msg = "Hello from Process B"
            print("[Client] Sending:", msg)
            client_sock.sendall(msg.encode('utf-8'))
        except Exception as e:
            print("[Client] Error:", e)
        finally:
            print("[Client] Connection closed.")


def partB_inter_process():
    print("\n=== Part B: Inter-Process Communication (Localhost) ===")

    # Create separate processes for server and client
    server_process = multiprocessing.Process(target=tcp_server)
    client_process = multiprocessing.Process(target=tcp_client)

    # Start both processes
    server_process.start()
    client_process.start()

    # Wait for both to finish
    server_process.join()
    client_process.join()

    print("Part B completed successfully!\n")


# ================================================================
# Main Execution
# ================================================================

if __name__ == "__main__":
    print("=== Socket Programming Lab ===")

    # Run Part A
    partA_intra_process()

    # Run Part B
    partB_inter_process()

    print("All parts completed successfully. Exiting program.")
