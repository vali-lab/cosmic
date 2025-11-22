import sys
sys.path.append("../build")  # pour le module C++ natif

import pyzmq_native
from cryptography.fernet import Fernet
import message_pb2

print("Python modules OK")

# --- Générer une clé de chiffrement ---
key = Fernet.generate_key()
cipher = Fernet(key)

# --- Créer un message protobuf ---
msg = message_pb2.TestMessage(sender="Alice", content="Hello World")
serialized = msg.SerializeToString()

# --- Chiffrer le message ---
encrypted = cipher.encrypt(serialized)

# --- Envoyer et recevoir via ZeroMQ natif ---
received = pyzmq_native.zmq_echo(encrypted.decode('latin1'))

# --- Déchiffrer le message ---
decrypted = cipher.decrypt(received.encode('latin1'))
msg2 = message_pb2.TestMessage()
msg2.ParseFromString(decrypted)

print("Message reçu via ZeroMQ natif + cryptography + protobuf:")
print(f"Sender: {msg2.sender}")
print(f"Content: {msg2.content}")

