import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def explain_status(code):
    messages = {
        200: "OK",
        201: "Created",
        400: "Bad Request",
        401: "Unauthorized",
        404: "Not found",
        500: "Internal Server Error"
    }
    return messages.get(code, "Unknown status code")

users_response = requests.get(f"{BASE_URL}/users")
users = users_response.json()
for user in users[:5]:
    print(f"{user['id']} - {user['name']} - {user['email']}")

new_post = {"title": "foo", "body": "bar", "userId": 1}
post_response = requests.post(f"{BASE_URL}/posts", json=new_post)
print(f"POST: {post_response.status_code}, id: {post_response.json()['id']}")

put_response = requests.put(f"{BASE_URL}/posts/1", json={"id": 1, "title": "foo", "body": "bar", "userId": 1})
patch_response = requests.patch(f"{BASE_URL}/posts/1", json={"title": "foo"})
delete_response = requests.delete(f"{BASE_URL}/posts/1")
print(f"PUT: {put_response.status_code} | PATCH: {patch_response.status_code} | DELETE: {delete_response.status_code}")

not_found_response = requests.get(f"{BASE_URL}/posts/9999")
print(f"GET /posts/9999 -> {not_found_response.status_code} {explain_status(not_found_response.status_code)}")
