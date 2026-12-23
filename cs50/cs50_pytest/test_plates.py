from plates import is_valid

def test_top2():#top 2 has to me char
	assert is_valid("CS50") == True
	assert is_valid('!c') == False
	assert is_valid(' c') == False
	assert is_valid('12') == False
	


def test_max_char():
	assert is_valid('abcde') == True
	assert is_valid('abc') == True
	assert is_valid('CS5') == True
	assert is_valid('5cs5454') == False

def test_min_char():
	assert is_valid('cs') == True
	assert is_valid('c') == False


def test_number():#LEFT
	assert is_valid('cs50xd') == False
	assert is_valid('cs50') == True
	assert is_valid('c5') == False
	assert is_valid('50cs') == False


def test_special_char():
	assert is_valid('cs50!') == False

def test_spaces():
	assert is_valid('cs 50') == False

def test_lead_zero():
	assert is_valid('cs05') == False
