
class Process:
    def __init__(self, pid, env, total):
        self.pid = pid
        self.env = env
        self.clock = 0
        self.queue = []
        self.total = total
        self.replies = 0

    def send_request(self):
        self.clock += 1
        timestamp = self.clock
        print(f"P{self.pid} REQUEST at {timestamp}")
        return (timestamp, self.pid)

    def receive_request(self, timestamp):
        self.clock = max(self.clock, timestamp) + 1

    def send_reply(self):
        return "OK"

    def receive_reply(self):
        self.replies += 1

    def can_enter_cs(self):
        return self.replies == self.total - 1