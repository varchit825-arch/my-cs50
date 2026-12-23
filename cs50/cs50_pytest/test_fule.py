import pytest
import fule

def test_fraction():
	assert fule.convert('1/2') == 50
	
def test_x():
	assert fule.convert('0/2') == 0
	with pytest.raises(ValueError):
		fule.convert('-1/3')
	with pytest.raises(ValueError):
		fule.convert('cat/3')


def test_y():
	assert fule.convert('1/4') == 25
	with pytest.raises(ZeroDivisionError):
		fule.convert('1/0')
	
	with pytest.raises(ValueError):
		fule.convert('1/2/3')
	
	with pytest.raises(ValueError):
		fule.convert('1/CAT')

def test_Bigx():
	with pytest.raises(ValueError):
		fule.convert('5/2')

#testing gauge
def test_E():
	assert fule.gauge(0) == 'E'
	assert fule.gauge(1) == 'E'

def test_F():
	assert fule.gauge(99) == 'F'
	assert fule.gauge(100) == 'F'

def test_midrange():
	assert fule.gauge(25) == '25%'
