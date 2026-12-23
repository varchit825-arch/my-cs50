from bank import value

def test_value_lowerStr():
	assert value('hello') == 0
	assert value('h') == 20
	assert value('why') == 100
	

def test_value_upperStr():
	assert value('HELLO') == 0
	assert value('H') == 20
	assert value('WHY') == 100
	
def test_value_int():
	assert value(0) == None
	
def test_value_float():
	assert value(9.990) == None

