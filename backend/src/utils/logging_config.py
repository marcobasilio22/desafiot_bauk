import logging

class Logger(logging.Logger):
    def __init__(self, name: str):
        super().__init__(name)
        self.setLevel(logging.DEBUG)
        self.propagate = True
        
        console_handler = ConsoleHandler()
        self.addHandler(console_handler)


class ConsoleHandler(logging.StreamHandler):
    def __init__(self, level: int = logging.DEBUG):
        super().__init__()
        formatter = logging.Formatter(
            "[%(filename)s] %(asctime)s - %(levelname)s - %(message)s",
            datefmt="%Y/%m/%d %H:%M:%S",
        )
        self.setFormatter(formatter)
        self.setLevel(level)


logging.setLoggerClass(Logger)

def logger_config():
    logging.getLogger()
