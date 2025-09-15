import io
import logging
from io import IOBase
from socket import socket, AF_INET, SOCK_STREAM

from varint import unpack_varint

log = logging.Logger(__name__)


class Server:

    def __init__(self):
        self.host = "localhost"
        self.port = 25565

        self.socket = socket(
            family=AF_INET,
            type=SOCK_STREAM
        )

        self.writer_index = 0
        self.reader_index = 0

    def handle_packet(self, array: bytes) -> dict[str, str]:
        packet_length = unpack_varint(
            io.BytesIO(array)
        )

        self.writer_index += packet_length
        self.reader_index += self.writer_index - packet_length

        packet_id = unpack_varint(
            io.BytesIO(array[self.reader_index:])
        )

        self.reader_index += len(bytes(packet_id))

        return {
            "length": packet_length,
            "id": packet_id,
            "data": [f"{byte:08b}" for byte in array[self.reader_index:]]
        }

    def start(self):
        log.info(f"Starting server on {self.host}:{self.port}")

        with self.socket:
            self.socket.bind((self.host, self.port))
            self.socket.listen()

            while True:
                log.info("Waiting for connection...")

                conn, addr = self.socket.accept()

                if conn:
                    log.info(f"Connected to {addr}")

                data = conn.recv(1024)

                print(self.handle_packet(data))