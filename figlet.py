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


def randomizer(data):
	r = random.choice(data)
	return r

def builder(font_type, user_input):
	f = Figlet(font=font_type)
	print(f.renderText(user_input))
		
if len(sys.argv)==1 or len(sys.argv)==3:
	x = input("Input : ")
	if len(sys.argv)==1:
		font_type = randomizer(popular_fonts)
		result = builder(font_type, x)
	elif len(sys.argv)==3:
		font_type = sys.argv[2]
		result = builder(font_type, x)
	
else:
	sys.exit()
