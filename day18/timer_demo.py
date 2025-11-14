import time

# -----------------------------------
# 1. Timing Decorator
# -----------------------------------
def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()

        result = func(*args, **kwargs)   # Execute the function

        end_time = time.time()
        elapsed = end_time - start_time
        print(f"⏱ Function '{func.__name__}' executed in: {elapsed:.5f} seconds")
        return result
    return wrapper


# -----------------------------------
# 2. Test Functions
# -----------------------------------
@timer_decorator
def slow_function():
    time.sleep(2)   # Simulate long process
    print("Slow function finished!")

@timer_decorator
def add_numbers(a, b):
    return a + b


# -----------------------------------
# 3. Run the test
# -----------------------------------
if __name__ == "__main__":
    slow_function()

    result = add_numbers(10, 20)
    print("Result:", result)
