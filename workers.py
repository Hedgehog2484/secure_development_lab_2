import string
import asyncio
from itertools import product


def worker_digits(hashfunc, inp_hash):
    for i in range(1, 10):
        print(i)
        for p in product(string.digits, repeat=i):
            h = hashfunc("".join(p).encode("utf-8"))
            if hasattr(h, 'hexdigest'):
                h = h.hexdigest()
            if h == inp_hash:
                return "".join(p)
    return None


def worker_alpha(hashfunc, inp_hash):
    for i in range(1, 10):
        for p in product(string.ascii_letters, repeat=i):
            h = hashfunc("".join(p).encode("utf-8"))
            if hasattr(h, 'hexdigest'):
                h = h.hexdigest()
            if h == inp_hash:
                return "".join(p)
    return None

def worker_alphanum(hashfunc, inp_hash):
    chars = string.digits + string.ascii_letters
    for i in range(1, 10):
        for p in product(chars, repeat=i):
            password = "".join(p)
            if password.isdigit():
                continue
            h = hashfunc(password.encode("utf-8"))
            if hasattr(h, 'hexdigest'):
                h = h.hexdigest()
            if h == inp_hash:
                return password
    return None


def worker_alphanum_special(hashfunc, inp_hash):
    chars = string.digits + string.ascii_letters + string.punctuation
    for i in range(1, 10):
        for p in product(chars, repeat=i):
            password = "".join(p)
            has_special = any(c in string.punctuation for c in password)
            if not has_special:
                continue
            h = hashfunc(password.encode("utf-8"))
            if hasattr(h, 'hexdigest'):
                h = h.hexdigest()
            if h == inp_hash:
                return password
    return None


async def worker_dictionary(hashfunc, inp_hash, stop_event=None):
    loop = asyncio.get_event_loop()
    
    def read_dictionary():
        with open("./dictionary.txt", mode="r", encoding="utf-8") as f:
            for line in f:
                if stop_event and stop_event.is_set():
                    return None
                line = line.strip()
                if line:
                    h = hashfunc(line.encode("utf-8"))
                    if hasattr(h, 'hexdigest'):
                        h = h.hexdigest()
                    if h == inp_hash:
                        return line
        return None
    
    result = await loop.run_in_executor(None, read_dictionary)
    return result


def worker_wrapper_digits(queue, hashfunc, inp_hash):
    result = worker_digits(hashfunc, inp_hash)
    if result is not None:
        queue.put(result)


def worker_wrapper_alpha(queue, hashfunc, inp_hash):
    result = worker_alpha(hashfunc, inp_hash)
    if result is not None:
        queue.put(result)



def worker_wrapper_alphanum(queue, hashfunc, inp_hash):
    result = worker_alphanum(hashfunc, inp_hash)
    if result is not None:
        queue.put(result)


def worker_wrapper_alphanum_special(queue, hashfunc, inp_hash):
    result = worker_alphanum_special(hashfunc, inp_hash)
    if result is not None:
        queue.put(result)


async def worker_wrapper_dict(queue, hashfunc, inp_hash, stop_event):
    result = await worker_dictionary(hashfunc, inp_hash, stop_event)
    if result is not None:
        queue.put(result)