import pytest
from fule import convert

def test_fraction():
	assert convert('1/2') == 50
	
def test_x():
	assert convert('0/2') == 0
	with pytest.raises(ValueError):
		convert('-1/3')
	with pytest.raises(ValueError):
		convert('cat/3')


def test_y():
	assert convert('1/4') == 25
	with pytest.raises(ZeroDivisionError):
		convert('1/0')
	
	with pytest.raises(ValueError):
		convert('1/2/3')
	
	with pytest.raises(ValueError):
		convert('1/CAT')

def test_Bigx():
	with pytest.raises(ValueError):
		convert('5/2')
