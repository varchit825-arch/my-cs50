import inflect
import sys

p = inflect.engine()#engine to use all grammer

names = []

while True:
	try:
		name = input("Name: ")
	except EOFError:
		print(f'\nAdieu, adieu, to ' + p.join(names))#using join for comma & and grammer
		sys.exit()
	names.append(name)
	
