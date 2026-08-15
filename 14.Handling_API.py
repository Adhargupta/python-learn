# import requests
# def fetch_user():
#     url = 'https://api.freeapi.app/api/v1/public/randomusers/user/random'
#     response = requests.get(url)
#     data = response.json()
#     # print(data)
#     # print(type(data))
#     # print(data['data'])

#     if data['success'] and 'data' in data:
#         user_data = data['data']
#         # print(type(user_data))
#         # print(user_data['login']['username'])
#         username = user_data['login']['username']
#         country = user_data['location']['country']
#         return username,country
#     else:
#         raise Exception('Faied to fetch user data')

# def main():
#     try:
#         username,country = fetch_user()
#         print(username, 'located in', country)
#     except Exception as e:
#         print(f'{e}')
# if __name__ == '__main__':
#     main()

import requests
def fetching_books():
    url = 'https://api.freeapi.app/api/v1/public/books?page=1&limit=10&inc=kind%2Cid%2Cetag%2CvolumeInfo&query=tech'
    response = requests.get(url)
    data = response.json()
    if data['success'] and "data" in data:
        print(data['data'])
def main():
    try:
        fetching_books()
    except Exception as e:
        print(e)
if __name__ == '__main__':
    main()
