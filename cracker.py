import asyncio
import threading
from multiprocessing import Process, Queue

from workers import (
    worker_wrapper_digits,
    worker_wrapper_alpha,
    worker_wrapper_alphanum,
    worker_wrapper_alphanum_special,
    worker_wrapper_dict
)


def crack_hash(hashfunc, inp_hash):
    result_queue = Queue()
    
    stop_event = threading.Event()
    
    proc_digits = Process(target=worker_wrapper_digits, args=(result_queue, hashfunc, inp_hash))
    proc_alpha = Process(target=worker_wrapper_alpha, args=(result_queue, hashfunc, inp_hash))
    proc_alphanum = Process(target=worker_wrapper_alphanum, args=(result_queue, hashfunc, inp_hash))
    proc_alphanum_special = Process(target=worker_wrapper_alphanum_special, args=(result_queue, hashfunc, inp_hash))
    
    proc_digits.start()
    proc_alpha.start()
    proc_alphanum.start()
    proc_alphanum_special.start()
    
    dict_thread = threading.Thread(
        target=lambda: asyncio.run(worker_wrapper_dict(result_queue, hashfunc, inp_hash, stop_event))
    )
    dict_thread.start()
    
    processes = [proc_digits, proc_alphanum, proc_alphanum_special]
    
    while True:
        if not any(p.is_alive() for p in processes) and not dict_thread.is_alive():
            break
        
        try:
            result = result_queue.get(timeout=0.1)
            if result is not None:
                stop_event.set()
                for p in processes:
                    if p.is_alive():
                        p.terminate()
                        p.join()
                return result
        except:
            pass
    
    for p in processes:
        p.join()
    dict_thread.join()
    
    return None


def loop(hashfunc, inp_hash):
    print("Запускаем параллельный перебор...")
    
    result = crack_hash(hashfunc, inp_hash)
    return result
