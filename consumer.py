
import time


class Consumer:

    def __init__(self, q):
        self.q = q

    def start(self):
        while True:
            event = self.q.get()

            if event is None:
                self.q.task_done()
                break

            print(f"Consumed: {event}")
            self.process(event)
            self.q.task_done()

    def process(self, event):
        time.sleep(0.5)

        event["amount"] = float(event["amount"])

        print(f"Processed transaction amount: {event['amount']}")

