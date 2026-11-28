import socket
import threading
import matplotlib.pyplot as plt

messages =[]
trans_array=[]
prop_array=[]


#global counters
i=0     # defined for ip addresses counter
ii=0     # defined for the Delay counter to shift the array 4 places if the code runs more than 1 time
ctr=0

#Every thing in capital is constants
PORT =5050 # port number
HEADER = 64 #how many bytes we will gonna receive are specified in the header
FORMAT = 'utf-8'
DISCONNECT_MESSAGE="!DISCONNECT"

SERVER= "127.0.0.1" #it will give us the ip address automaticaly
ADDR = (SERVER,PORT)
#print(Server)

server = socket.socket(socket.AF_INET,socket.SOCK_STREAM) #creating socket (family,type)
server.bind(ADDR) # to bind we must have ip and port number

def handle_client(conn,addr): # this function will run in parallel due to threads
    global trans_array
    global ctr
    print(f"[NEW CONNECTION]{ addr } connnected")
    connected = True
    count = 32
    transm = 0
    prop =0
    global ii 
    while connected:
        msg_Length = conn.recv(HEADER).decode(FORMAT)  # decode --> bytes convert it to string (how many bytes of the message)
            # bec every time we send a message we need to encode it to a byte format
        if msg_Length: #if the message is not null bec if null we wil get some errors
            msg_Length = int(msg_Length) # "msg_lenght " convert it to int
            msg =conn.recv(msg_Length).decode(FORMAT)
            
            #disconnect handling
            if msg == DISCONNECT_MESSAGE:
                connected=False
        
            print (f"[{addr}]{msg}")
            
            if count>0 :
                # if msg != DISCONNECT_MESSAGE :
                    msg =int(msg)
                    messages.append(msg)
                    count = count - 1
            if count == 0:
                for ctr in range (8) :
                    print("Length of bits  = ",messages[ii])
                    print("Rate of Transimission = ",messages[ii+1])
                    transm = messages[ii]/messages[ii+1]
                    print ("The Transmission delay = ",transm)
                    trans_array.append(transm)
                    #########################
                    print("Distance  = ",messages[ii+2])
                    print("Speed = ",messages[ii+3])
                    prop = messages[ii+2]/messages[ii+3]
                    print ("The Propagation delay = ",prop)
                    prop_array.append(prop)
                    ii=ii+4
                count = 32
            trans_array.sort()
            print(trans_array)
            print(prop_array)

            # trans_array.append(transm)
            res = transm + prop
            conn.send(str(res).encode(FORMAT))
            # print(server.recv(2048).decode(FORMAT))
    conn.close()
def start():
    server.listen()
    print (f"[Listening]Server is listening on {SERVER}") # what ip addresses the server is running on
    while True : #listen until the server crashes or we turn it off
        conn , addr= server.accept() # it will wait untill new connection occurs
        thread = threading.Thread(target=handle_client,args=(conn,addr))
        thread.start()
        print (f"[Active CONNECTIONS]{threading.active_count()-1}")
        
        plt.plot(trans_array,prop_array)
        plt.xlabel('Transmition Delay')
        plt.ylabel('Propagation Delay')
        plt.title("A graph between Transmition and propagation delay")
        plt.show()
        # bec the start thread is always running we sub it by 1

print("[STARTING] server is starting...")
start()