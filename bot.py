import requests
import json
import time
import defs
import mysql.connector

with open("config.json" ,"r",encoding="utf-8" )as file:
    config = json.load(file)
    
TOKEN = config["TOKEN"]
BASE_URL = config["BASE_URL"]

new_update_id=0
last_update_id =0
while True:
    updates = defs.updates()
    data = updates.json()
    key = data["result"][-1]
    keyres = False
    textres = False
    message= data["result"][-1]["message"]
    
    if "message" in key:
        text = message["text"]
        chatid = message["chat"]["id"]
        textres = True
        
    if "callback_query" in key:
        keyback = key["callback_query"]["data"]
        chatid = message["chat"]["id"]
        keyres = True

    last_update_id = new_update_id
    new_update_id = data["result"][-1]["update_id"]
    adminid = 788075968

    if last_update_id < new_update_id:
        defs.userid(chatid)
        if keyres == True:
            print(keyback)

        if textres == True:
           if text == "/start":
                defs.sendmessage(chatid,"helloooooooooo") 

        if int(chatid) == adminid and text == "/admin":
            defs.admin(chatid)

        
    
    time.sleep(0.5)