import requests as rq
import json
import os
from logger import logger



def GetTableData(page, sort_by, sort_desc, query):

    resp = rq.get(
        os.getenv("LLM_ADDRESS") + "/getTableData", 
        headers={
            "Content-Type" : "application/json",
            "Authorization" : os.getenv("LLM_TOKEN")
        },
        params={
            "page" : page,
            "sort_by" : sort_by,
            "sort_desc" : sort_desc,
            "query" : query
        }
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
