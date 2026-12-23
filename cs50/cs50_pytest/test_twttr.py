from twttr import shorten

def test_shorten_uppercase():
	assert shorten("CHECK UPPER") == "CHCK PPR"

def test_shorten_int():
	assert shorten(5) == "invalid input"

def test_shorten_Bool():
	boolean = [True,False]
	for i in boolean:
		assert shorten(i) == 'invalid input'

