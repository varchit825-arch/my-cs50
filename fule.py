def main():
	while True:
		try:
			user = convert(input("Fraction: "))
		except (ValueError, ZeroDivisionError):
			pass
		else:
			break
			
	result = gauge(user)
	print(result)

#for converting in rounded percentage
def convert(fraction):
	split_index = 0
	for i in range(len(fraction)):
		if fraction[i] == '/':
			split_index = i
			break
	
	if split_index == 0 or int(fraction[:i]) < 0 or (int(fraction[:i]) > int(fraction[i+1:]) and int(fraction[i+1:])>0):
		raise ValueError
	else:
		try:
			return round(int(fraction[:i])/int(fraction[i+1:])*100)
		except (ValueError, ZeroDivisionError):
			raise

#converting percent into string
def gauge(percentage):
	if percentage <= 1 :
		return 'E'
	elif percentage >= 99:
		return'F'
	else:
		return f"{percentage}%"


if __name__ == "__main__":
	main()
