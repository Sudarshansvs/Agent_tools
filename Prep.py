#threading 
import threading
import time



def sample(a, b):
    for i in range(a):
        time.sleep(a)
    
    print(f"Sum of {a} and {b} is {a+b}")
    return a+b+(a+b)

thread = threading.Thread(target=sample, args=(3,10))
thread.start()
thread.join()







#decorators 
def log_execution(func):
    def wrapper(*args, **kwargs):
        print(f"Executing {func.__name__} with arguments: {args} and keyword arguments: {kwargs}")
        result = func(*args, **kwargs)
        print(f"Finished executing {func.__name__} with result: {result}")
        return result
    return wrapper

@log_execution
def example_function(x, y):
    return x + y

# example_function(5, 10)
