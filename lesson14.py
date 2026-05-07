# 1. Lambda ilə recursive factorial
# factorial = lambda n: 1 if n == 0 else n * factorial(n - 1)
# eded = int(input("Ededi daxil edin: "))
# print(factorial(eded))


# 2. Dictionary datalarını düzləşdirən recursive funksiya

# letdict = {
#     'a': 1,
#     'v': {'b': 2},
#     'c': {'f': 3, 'c': 3, 'h': {'r': 5}, 'p': 3},
#     'y': 9
# }

# yeni_dict = {}

# def duzlesdir(d):
#     for key, value in d.items():

#         if type(value) == dict:
#             duzlesdir(value)

#         else:
#             yeni_dict[key] = value

# duzlesdir(letdict)

# print(yeni_dict)


# 3. Rəqəmlərinin cəmi ən yüksək olan ədəd

# ededler = [
#     85856, 73930, 95298, 57870, 99688,
#     92907, 13075, 12905, 52948, 97687,
#     10832, 78757, 99502, 65889, 34618,
#     59109, 83419, 31486, 94522, 34400
# ]

# maks_eded = 0
# maks_cem = 0

# for i in ededler:

#     cem = sum(map(int, str(i)))

#     if cem > maks_cem:
#         maks_cem = cem
#         maks_eded = i

# print(maks_eded)