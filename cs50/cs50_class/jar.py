import emoji

class Jar:
	def __init__(self):
		self.n = 0
		self.capacity = 12
		if self.capacity < 0 :
			raise ValueError


	def __str__(self):
		e = emoji.emojize(":cookie:", language="alias")
		return e*self.n


	def deposite(self, n):
		if self.n+n > self.capacity:
			raise ValueError
		else:
			self.n += n


	def withdraw(self, n):
		if self.n-n <0:
			raise ValueError
		else:
			self.n -= n

	def capacity(self):
		return self.capacity

	@property
	def size(self):
		return self.n

jar = Jar()
jar.deposite(12)
print(str(jar))
jar.withdraw(5)
print(str(jar))

if __name__=="__main__":
	main()
