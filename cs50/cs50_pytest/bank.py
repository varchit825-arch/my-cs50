def main():
	user = input("Greeting: ")
	result = value(user)
	print(f"${result}")


def value(greeting):
	if isinstance(greeting,str):
		greet = greeting.lower()
		if greet[:5] == 'hello':
			return 0
		elif greet[0] == 'h' and greet != 'hello':
			return 20
		else:
			return 100

if __name__ == "__main__":
	main()
