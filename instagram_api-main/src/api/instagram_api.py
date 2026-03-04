import json
import requests

from api.config import INSTAGRAM_ACCESS_TOKEN
from config import INSTAGRAM_APP_ID

# from config import INSTAGRAM_ACCESS_TOKEN


redirect_uri="http://localhost"
INSTAGRAM_APP_ID 

# ACCESS_TOKEN = "BURAYA_ACCESS_TOKEN_YAZ"
USER_ID = "me"  # Eğer kendi hesabınsa 'me' kullanabilirsin

# url = f"https://graph.facebook.com/v19.0/{USER_ID}?fields=id&access_token={INSTAGRAM_ACCESS_TOKEN}"
def get_user_id():
    url = f"https://graph.instagram.com/v22.0/me?fields=id&access_token={INSTAGRAM_ACCESS_TOKEN}"
    response = requests.get(url)
    print(response.text)
    # return response.json()["id"]

def get_user_info():
    url = f"https://graph.instagram.com/v22.0/{USER_ID}?fields=id,name&access_token={INSTAGRAM_ACCESS_TOKEN}"
    response = requests.get(url)
    print(response.json)
    return response.json


# USER_ID = 1137159217962389  # Instagram User ID from up url
# USER_ID = 2648786565330144  # Instagram User ID from up url


def get_user_media():
    url = f"https://graph.instagram.com/v19.0/{USER_ID}?fields=media&access_token={INSTAGRAM_ACCESS_TOKEN}"
    response = requests.get(url)
    print(response.json())
    return response.json()

def deneme():
    url = f"https://graph.instagram.com/v22.0/me?fields=id,username,account_type&access_token={INSTAGRAM_ACCESS_TOKEN}"
    response= requests.get(url)
    print(response.text)

def denem():
    url = f"https://api.instagram.com/oauth/authorize?client_id={INSTAGRAM_APP_ID}&redirect_uri={redirect_uri}&scope=username&response_type=code"
    response= requests.get(url)
    print(response.text)
   
    # for post in data.get("data", []):
#     print(f"ID: {post.get('id')}")
#     print(f"Caption: {post.get('caption')}")
#     print(f"Media Type: {post.get('media_type')}")
#     print(f"Media URL: {post.get('media_url')}")
#     print(f"Timestamp: {post.get('timestamp')}")
#     print("-" * 50)

# get_user_id() # 2648786565330144
# get_user_info() # {'id': '2648786565330144', 'username': 'mertcobanov'}
# get_user_id() # {'id': '2668190466723087'}
# get_user_media()

denem()