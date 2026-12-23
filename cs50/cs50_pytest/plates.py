def main():
	plate = input("Plate: ")
	if is_valid(plate):
		print("Valid")
	else:
		print("Invalid")



def is_valid(s):
	if s.isalnum() and (2 <= len(s) <= 6) and s[:2].isalpha():
		for i in s[2:]:
			if i.isdigit():
				i_index = s.index(i)
				return s[i_index:].isdigit() and s[i_index] != '0'
		return True
	else:
		return False


if __name__=="__main__":
	main()
