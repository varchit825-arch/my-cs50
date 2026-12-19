import json
import requests
import sys


if len(sys.argv) == 2:
	try:
		n = float(sys.argv[1])
	except ValueError:
		print("Entered value Must Be Float")
		sys.exit()

	try:
		response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=7c852fcc064c3689205327f580cb8c5c190e34a7e0d7bfda416ce07090072589")
	except requests.RequestException:
		print("request Error")
		sys.exit()
	else:
		parsed_data = response.json()
		
	price = parsed_data["data"]["priceUsd"]
	amount = float(price) * n
	print(f"${amount:,.4f}")


else:
	sys.exit()
