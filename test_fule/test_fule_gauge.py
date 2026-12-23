import pytest
from fule import gauge


#testing gauge
def test_E():
	assert gauge(0) == 'E'
	assert gauge(1) == 'E'

def test_F():
	assert gauge(99) == 'F'
	assert gauge(100) == 'F'

def test_midrange():
	assert gauge(25) == '25%'
