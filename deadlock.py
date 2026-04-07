import threading   # modul untuk membuat dan mengelola thread
import time        # modul untuk fungsi sleep (jeda waktu)

resource1 = threading.Lock()   # kunci/mutex untuk resource 1
resource2 = threading.Lock()   # kunci/mutex untuk resource 2

def process1():
    print("p1 ambil Resource 1")
    resource1.acquire()   # T1 mengunci resource1 ✓
    
    time.sleep(1)         # jeda 1 detik (memberi waktu T2 juga mengunci resource2)
    
    print("p1 menunggu rescource 2")
    resource2.acquire()   # T1 menunggu resource2 — tapi sudah dipegang T2 → BLOCKED

def process2():
    print("p2 ambil resource 2")
    resource2.acquire()   # T2 mengunci resource2 ✓
    
    time.sleep(1)         # jeda 1 detik
    
    print("p2 menunggu resource 1")
    resource1.acquire()   # T2 menunggu resource1 — tapi sudah dipegang T1 → BLOCKED

t1 = threading.Thread(target=process1)   # buat thread 1
t2 = threading.Thread(target=process2)   # buat thread 2

t1.start()   # jalankan thread 1
t2.start()   # jalankan thread 2

t1.join()    # tunggu thread 1 selesai — tidak akan pernah selesai (deadlock)
t2.join()    # tunggu thread 2 selesai — tidak akan pernah selesai (deadlock)