from web3 import Web3

# Base Mainnet RPC
RPC_URL = "https://mainnet.base.org"

w3 = Web3(Web3.HTTPProvider(RPC_URL))

if w3.is_connected():
    print("Connected to Base network 🚀")

    latest_block = w3.eth.block_number
    print("Latest block:", latest_block)
else:
    print("Connection failed ❌")
