n=267
total =0
product=0
total=total + n%10
n=n//10
product = product*(n%10)
n=n//10
return product -total
