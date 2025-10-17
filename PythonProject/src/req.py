import requests as rq

# response=rq.get("https://google.com")
# print("Status Code, ",response.status_code)
# print("Response Text",response.text)


# url="https://www.google.com/url?sa=i&url=https%3A%2F%2Fwww.vecteezy.com%2Ffree-photos%2Fnatural-environment&psig=AOvVaw3VjqPbOOVD38d9oZNsxa_a&ust=1758370496073000&source=images&cd=vfe&opi=89978449&ved=0CBUQjhxqFwoTCIDIjdzm5I8DFQAAAAAdAAAAABAE"
#
# response=rq.get(url)
# print("Status Code, ",response.status_code)
# with open("downloaded_image.png","wb") as f:
#     f.write(response.content)
# print("Image downloaded")



post_url = "https://httpbin.org/post"
data = {
    "username": "myuser",
    "password": "mypassword"
}

response = rq.post(post_url, data=data)
print(response.text)





