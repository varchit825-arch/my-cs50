import pytest
import emoji
from jar import Jar


def test_init():
	jar = Jar()
	assert jar.n == 0
	assert jar.capacity == 12
	

def test_init_capacity():
	with pytest.raises(ValueError):
		Jar(-1)


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
	jar = Jar()
	# for above capacity
	with pytest.raises(ValueError):
		jar.deposit(13)
	#for -ve int
	with pytest.raises(ValueError):
		jar.deposit(-1)


def test_withdraw():
	jar = Jar()
	jar.deposit(1)
	with pytest.raises(ValueError):
		jar.withdraw(3)
	#for -ve int
	with pytest.raises(ValueError):
		jar.withdraw(-1)
