pr_nombre = int(input('Premier nombre : '))
de_nombre = int(input('Deuxième nombre : '))

if (pr_nombre < 0 and de_nombre < 0) or (pr_nombre > 0 and de_nombre > 0):
    print('Produit positif')

elif pr_nombre == 0 or de_nombre == 0:
    print('Produit nul')

else:
    print('Produit négatif')
    