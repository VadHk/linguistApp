def beatifull_print(func):
    def wrapper(*args, **kwargs):
        print(f"-----------------------------------------------")
        result = func(*args, **kwargs)
        print(f"-----------------------------------------------")
        return result
    return wrapper
