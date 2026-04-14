import socket
import threading
from game import Game

HOST = "0.0.0.0"
PORT = 5555

clients = []
scores = {}
lock = threading.Lock()

game = Game()