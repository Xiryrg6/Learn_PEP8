import time
from functools import wraps


def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Function {func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper


@timer
def heavy_computation(n):
    return sum(i * i for i in range(n))


numbers = [1, 2, 3, 4, 5]
squared = [x * x for x in numbers]
filtered = [x for x in squared if x > 10]