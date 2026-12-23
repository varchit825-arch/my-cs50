def main():
	word = input("Input: ")
	result = shorten(word)
	print("Output: ", result)

def shorten(word):
	check = ['a','e','i','o','u']
	new_str = ''
	if isinstance(word, str):
		for i in word:
			if i.lower() not in check:
				new_str+=i
	
		return new_str
	else:
		return 'invalid input'

if __name__ == "__main__":
	main()
