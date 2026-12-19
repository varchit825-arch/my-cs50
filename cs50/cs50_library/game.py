import random
import sys

def main():
	user = user_input('Level: ')
	p = random.randint(1,user)
	game(p)

def user_input(prompt):
	while True:
		try:
			n = int(input(f"{prompt}"))
		except ValueError:
			pass
		else:
			if n <= 0:
				pass
			else:
				return n

def game(p):
	while True:
		user = user_input("Guess")
		if user == p:
			print('Gused right!')
			sys.exit()
		elif user < p:
			print('Too Small')
		elif user > p:
			print('Too Large')


if __name__ == "__main__":
    main()
