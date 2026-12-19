import random


def main():
	level = get_level()
	score = 0
	for i in range(10):
		x = generate_integer(level)
		y = generate_integer(level)
		user = user_input(x,y)
		if x+y != user:
			print("EEE")
			#for wrong answer asking 3 times 
			count = 2
			while count >= 1:
				user = user_input(x,y)
				if x+y == user:
					score += 1
					break
				else:
					print("EEE")
					count-=1
			if count == 0:
				print(f"{x} + {y} = {x+y}")
		else:
			score+=1
	print(f"Score: {score}")



def user_input(x,y):
		try:
			return int(input(f"{x} + {y} = "))
		except ValueError:
			return None


def get_level():
	while True:
		try:
			n = int(input("Level: "))
		except ValueError:
			pass
		else:
			if n <= 0 or n not in (1,2,3):
				pass
			else:
				return n




def generate_integer(level):
	if level not in (1,2,3):
		raise ValueError("Level must be 1,2, or 3")
	digit_1 = 0 if level == 1 else 1*(10**(level-1))
	number = random.randint(digit_1,10*(10**(level-1))-1)
	return number




if __name__ == "__main__":
    main()
