# slicing = membuat substring dari mengambil elements string yang lain
#               indexing[] or slice()
#               [start:stop:step]
name = "Fiwar Madhan"

first_name = name[:6] #kalau kosong artinya mulai dari index 0 dan 0 itu masuk sampai 1 indeks sebelum indeks terakhir di []
last_name = name[5:]#seluruh huruf didalam indeks ini 5 gabakal jadi output. yang jadi output itu sisanya yang include indeks di []
funky_name = name[0:5:1]#[a:b:c] a itu buat startnya dan dia include terus b outputnya 1 indeks sebelum b dan terakhir c itu jumlah lompatan tiap huruf misalnya c =2 artinya dari indeks 0 ke indeks 2 outputnya 1 ga masuk
reversed_name = name[:-7:-1]#menghasilkan output kebalikan dari asal kayak funky tapi dibalik aja


# print(reversed_name)
website1 = "https://instagram.com"
website2 = "https://wikipedia.com"


slice = slice(8,-4)

print(website1[slice])
print(website2[slice])
