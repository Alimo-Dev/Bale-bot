import requests
import json

with open("config.json" ,"r",encoding="utf-8" )as file:
    config = json.load(file)
TOKEN = config["TOKEN"]
BASE_URL = config["BASE_URL"]



def sendmessage(chatid,text):
        requests.post(
            f"{BASE_URL}/sendMessage",
            json={
                "chat_id" : chatid,
                "text" : text
            }
        )


def updates():
    response = requests.get(
        f"{BASE_URL}/getUpdates"
    )
    return response


def userid(chatid):
    with open("userdata.json","r") as file:
        userdata = json.load(file)
    if chatid not in userdata["users"]:
         userdata["users"].append(chatid)
    with open("userdata.json", "w")as file:
         json.dump(userdata, file,indent=4)


def admin(chatid):
     requests.post(
          f"{BASE_URL}/sendMessage",
            json={
                "chat_id" : chatid,
                "text" : "یک مورد را انتخاب کنید",
                "reply_markup":{
                     "inline_keyboard":[
                          [
                            {
                               "text" : "ارسال پیام همگانی",
                               "callback_data" : "all message"
                            },
                            {
                               "text" : "نمایش کاربران",
                               "callback_data" : "show users"
                            }
                          ]
                    ]
                }
            }
     )
     