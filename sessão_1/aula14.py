a = "A"
b = "b"
c = 1.123

string = "a={nome1} a={nome1} a={nome1} b={nome2} c={nome3:.2f}"
formato = string.format(nome1=a, nome2=b, nome3=c)  # "a {} {} {}".format(a, b, c)

print(formato)
