from opcua_server import server, temperature, pressure
from opcua import ua
import time, random


if __name__ == "__main__":
    # start the server
    server.start()
    print("OT Server is running at opc.tcp://127.0.0.1:4849")

    # run the server infinitely
    try:
        while True:
            time.sleep(1000 * 5) / 1000  # sleep for 5 seconds

    except KeyboardInterrupt:
        print("Shutting down server...")
        server.stop()