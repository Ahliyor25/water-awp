import requests as rq
import json
import os
from logger import logger
from io import BytesIO


def DownloadQuery(query):
    resp = rq.get(
        os.getenv("LLM_ADDRESS") + "/downloadQuery", 
        headers={
            "Content-Type" : "application/json",
            "Authorization" : os.getenv("LLM_TOKEN")
        },
        params={
            "query" : query
        }
    )


    if resp.status_code != 200:
        logger.error(str(resp.status_code), resp.text)
        return None

    try:
        responseBytes = BytesIO(resp.content)
    except Exception as e:
        logger.error(str(e), resp.text)

        return None

    return responseBytes
