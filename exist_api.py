import requests
url = "https://official-joke-api.appspot.com/random_joke"
try:
    response = requests.get(url)
    if response.status_code==200:
        joke = response.json()
        print("A : ",joke['setup'])
        print("B : ",joke['punchline'])
    else:
        print("Error",response.status_code)
except Exception as e:
    print("Error",e)