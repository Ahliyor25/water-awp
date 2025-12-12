import requests as rq
import json
import os
from logger import logger

def SendQuery(_query, dataset, _userid, _chatid, _reply_query) -> dict|None:
    
    resp = rq.post(
        os.getenv("LLM_ADDRESS")+"/send", 
        json = {
            "query": _query,
            "dataset": dataset,
            "user_id": _userid,
            "chat_id": _chatid,
            "reply_query": _reply_query
        },
        headers={
            "Content-Type" : "application/json",
            "Authorization" : os.getenv("LLM_TOKEN")
        }
    )

    if resp.status_code != 200:
        logger.error(str(resp.status_code), resp.text, query=_query, dataset=dataset, user_id=_userid, chat_id=_chatid)
        return None
    try:
        responseJson =resp.json()
    except Exception as e:
        logger.error(str(e), query=_query, dataset=dataset, user_id=_userid, chat_id=_chatid, api_response=resp.text)

        return None

    return responseJson
