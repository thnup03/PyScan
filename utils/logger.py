import logging

def setup_logger(name='pyscanpro', log_file='app.log', level=logging.INFO):
    formatter = logging.Formatter('%(asctime)s-%(levelname)s-%(message)s')

    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        handler = logging.FileHandler(log_file)
        handler.setFormatter(formatter)

        console = logging.StreamHandler()
        console.setFormatter(formatter)

        logger.addHandler(handler)
        logger.addHandler(console)

    return logger
