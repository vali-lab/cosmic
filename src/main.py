import zmq
from cryptography.fernet import Fernet
from google.protobuf.message import Message

print("Python modules OK")

# Test simple ZeroMQ
context = zmq.Context()
socket = context.socket(zmq.PAIR)
socket.bind("tcp://127.0.0.1:5555")
print("ZeroMQ socket ready")

# Test Cryptography
key = Fernet.generate_key()
cipher = Fernet(key)
token = cipher.encrypt(b"Hello World")
message = cipher.decrypt(token)
print("Cryptography test:", message)

# Test Protobuf
# (just import check)
print("Protobuf import successful")

