import requests as rq
import json
import os
from logger import logger



def get_database_info():
    resp = rq.get(
        os.getenv("LLM_ADDRESS") + "/getDatabaseInfo", 
        headers={
            "Content-Type" : "application/json",
            "Authorization" : os.getenv("LLM_TOKEN")
        },
    )


    if resp.status_code != 200:
        logger.error(str(resp.status_code), resp.text)
        return None
    try:
        responseJson =resp.json()
    except Exception as e:
        logger.error(str(e), resp.text)

        return None

    return responseJson
