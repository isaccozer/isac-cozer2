idade = int(input("Qual sua idade? "))

if idade <= 10:
  print ("Criança")

elif idade >= 11 and idade <= 17:
  print ("Adolecente")

elif idade >= 18 and idade <=59:
  print ("Adulto")

else:
  print ("Idoso")