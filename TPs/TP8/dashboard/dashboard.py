import time

class Dashboard:
    def __init__(self, consumer_a, consumer_b):
        self.a = consumer_a
        self.b = consumer_b

    def run(self):
        print("DASHBOARD STARTED")

        while True:
            print("\n" + "=" * 40)
            print("DASHBOARD")

            print("\n[Consumer A]")
            for k, v in self.a.stats.items():
                print(k, ":", v)

            print("\n[Consumer B]")
            for k, v in self.b.stats.items():
                print(k, ":", v)

            print("=" * 40)

            time.sleep(5)