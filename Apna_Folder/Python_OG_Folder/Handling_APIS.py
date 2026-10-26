import requests

def get_request(url, params=None, headers=None):
    response = requests.get(url, params=params, headers=headers)
    return response.json()

def post_request(url, data=None, json=None, headers=None):
    response = requests.post(url, data=data, json=json, headers=headers)
    return response.json()

def put_request(url, data=None, headers=None):
    response = requests.put(url, data=data, headers=headers)
    return response.json()

def delete_request(url, headers=None):
    response = requests.delete(url, headers=headers)
    return response.json()

# Example usage:
if __name__ == "__main__":
    url = "https://api.example.com/data"
    params = {'key': 'value'}
    headers = {'Authorization': 'Bearer YOUR_ACCESS_TOKEN'}

    # GET request
    response = get_request(url, params=params, headers=headers)
    print("GET response:", response)

    # POST request
    data = {'key': 'value'}
    response = post_request(url, json=data, headers=headers)
    print("POST response:", response)

    # PUT request
    data = {'key': 'new_value'}
    response = put_request(url, data=data, headers=headers)
    print("PUT response:", response)

    # DELETE request
    response = delete_request(url, headers=headers)
    print("DELETE response:", response)