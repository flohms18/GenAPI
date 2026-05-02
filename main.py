from dotenv import load_dotenv
import os
import requests

load_dotenv()


api_key = os.environ.get('API_KEY')
url = "https://quizapi.io/api/v1/quizzes?limit=5"

print(api_key)


response = requests.get(
    url,
    params={
        "api_key" : api_key
    },
)

data = response.json()

print(data)



