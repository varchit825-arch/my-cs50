import emoji
#some changes
class Jar:
	def __init__(self, capacity=12):
		self.n = 0
		self.capacity = capacity
		if self.capacity < 0 :
			raise ValueError


	def __str__(self):
		e = emoji.emojize(":cookie:", language="alias")
		return e*self.n


	def deposit(self, n):
		if self.n+n > self.capacity or n < 0:
			raise ValueError
		else:
			self.n += n


	def withdraw(self, n):
		if self.n-n <0 or n < 0:
			raise ValueError
		else:
			self.n -= n

	def capacity(self):
		return self.capacity

	@property
	def size(self):
		return self.n

