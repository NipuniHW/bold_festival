import socket
import qi

class Connection:
    def __init__(self):
        self.session = qi.Session()

    def connect(self, ip, port):
        # Connect to the robot
        print("Connect to the robot...")
        # qi's connect() has no timeout and hangs forever on an unreachable
        # address, so check the port is reachable first.
        try:
            socket.create_connection((ip, int(port)), timeout=3).close()
        except (socket.error, ValueError) as e:
            raise RuntimeError("{0}:{1} is not reachable ({2}). Is this computer "
                               "on the same network as the robot?".format(ip, port, e))
        try:
            self.session.connect("tcp://{0}:{1}".format(ip, port))
            print("Session Connected....!")
            return self.session
        except Exception as e:
            print("Could not connect to Pepper:", e)
            raise
        # finally:
        #     # Close the connection
        #     self.session.close()