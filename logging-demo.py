import logging
from os import fsdecode
from fastapi import FastAPI
import fastapi

app = FastAPI()

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] (line %(lineno)d) - %(levelname)s - %(message)s",
    datefmt="%m-%d-%Y %H:%M:%S"
)

@app.get('/debug')
def debug_route():
    logging.info('Debug endpoint hit.')
    logging.info('Another one right here')
    return {'message': 'check logs!'}
