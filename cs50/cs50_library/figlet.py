from pyfiglet import Figlet
import random
import sys


popular_fonts = [
    "standard",
    "slant",
    "big",
    "block",
    "bubble",
    "digital",
    "doom",
    "isometric1",
    "letters",
    "mini",
    "script",
    "shadow",
    "small",
    "smslant",
    "speed",
    "starwars",
]

def take_input():
	x = input("Input : ")
	return x
def randomizer(data):
	r = random.choice(data)
	return r

def builder(font_type, user_input):
	f = Figlet(font=font_type)
	print(f.renderText(user_input))
		
if len(sys.argv)==1 or len(sys.argv)==3:
	if len(sys.argv)==1:
		x = take_input()
		font_type = randomizer(popular_fonts)
		result = builder(font_type, x)
	elif len(sys.argv)==3:
		info = ['-f','--font']
		if sys.argv[2] in popular_fonts and sys.argv[1] in info:
			x = take_input()
			font_type = sys.argv[2]
			builder(font_type, x)
		else:
			print('wrong information passed')
			sys.exit()
	
else:
	sys.exit()
