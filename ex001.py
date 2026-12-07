nome = input("Digite seu nome:")
idade = int(input("Digite usa idade:"))
altura = float(input("Digite sua altura:"))
genero = input("Qual seu gênero [ M / F]:")

ehMaior = idade >= 18
ehAlto = altura >= 1.70
ehHomen = genero == "M"

if ehMaior:
	if ehHmoen:
		if ehAlto:
			print("Homen alto, pode entar")
		else:
			print("Homen baixo, não pode entrar")
	else:
		print("Mulher, pode entrar")
else:
	print("Menor de idade, não pode entar")
