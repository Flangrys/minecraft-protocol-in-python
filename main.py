from server import Server

if __name__ == '__main__':
    srv = Server()

    try:
        srv.start()

    except KeyboardInterrupt:
        srv.socket.close()
