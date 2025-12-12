import requests



def SendTgMessage(user, dataset):
    TOKEN = "6491870240:AAES-tU3Dw-4cg8G4wfxB7rzxEJEnFTRNs4"
    chat_id = "-1001859636286"
    message = f"В fastsql загрузили файл, вам необходимо настроить промт\nDataset: {dataset}\nUser: {user}\n"
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage?chat_id={chat_id}&text={message}"
    requests.get(url)

    return