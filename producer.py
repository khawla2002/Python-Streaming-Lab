
import csv
import time
from queue import Queue


class CSVProducer:

    def __init__(self, csv_path, q, delay=1.0):
        self.csv_path = csv_path
        self.q = q
        self.delay = delay

    def start(self):
        with open(self.csv_path, mode="r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                print(f"Produced: {row}")
                self.q.put(row)
                time.sleep(self.delay)

        # Tell the consumer that production is finished
        self.q.put(None)

   
