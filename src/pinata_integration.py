import os
import requests


def upload_pinata(filepath):
    url = "https://api.pinata.cloud/pinning/pinFileToIPFS"
    jwt = os.environ["PINATA_JWT"]
    headers = {'Authorization': f'Bearer {jwt}'}

    with open(filepath, 'rb') as file:
        response = requests.post(url, files={'file': file}, headers=headers)
        return response.json()['IpfsHash']

# print(upload_pinata("Bounce.mid"))

# To get link to file
# ipfs.io/ipfs/RESULTINGHASH
