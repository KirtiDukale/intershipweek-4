import requests
url="https://jsonplaceholder.typicode.com/posts"
my_data={
    "title":"my first post",
    "body": "this is my content of my post",
    "userId":1
}
response=requests.post(url,json=my_data)
print("status code:", response.status_code)
print(response.json())