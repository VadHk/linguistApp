from .decorators.decorators import beatifull_print


class Tools:
    @staticmethod
    @beatifull_print
    def print_status(message):
        print(f"Status: {message}")