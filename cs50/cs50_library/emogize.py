import emoji
import sys
while True:
	x = input("Input : ")
	if x == 'exit':
		sys.exit()
	elif x == 'test':
		obj = [':1st_place_medal:',	':2nd_place_medal:', ':thumbs_up:',':red_heart:']
		d = {x : emoji.emojize(x, variant='emoji_type') for x in obj}
		
		print(d)
	else:
		print(emoji.emojize(f'Output : {x}', variant='emoji_type'))
