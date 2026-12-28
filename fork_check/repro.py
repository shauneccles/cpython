import sys, threading, time, zlib
DATA = b"x" * 6000
def worker(stop):
    while not stop.is_set():
        end = time.perf_counter() + 0.002
        while time.perf_counter() < end:
            pass
        zlib.crc32(DATA)
stop = threading.Event()
thread = threading.Thread(target=worker, args=(stop,))
thread.start()
longest = 0.0
start = time.perf_counter()
while time.perf_counter() - start < 2.0:
    before = time.perf_counter()
    time.sleep(0.001)
    longest = max(longest, time.perf_counter() - before)
stop.set()
thread.join()
print(f"{longest * 1000:.0f}", end=" ")
