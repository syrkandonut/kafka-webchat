from fastapi import FastAPI

def create_app():
    return FastAPI(
        title='Web Chat',
        docs_url='/api/docs',
        description='Web Chat on Kafka',
        debug=True,
    )