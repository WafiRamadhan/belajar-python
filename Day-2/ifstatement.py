#if statement = blok kode yang bakal di eksekusi jika kondisi itu true

age = int(input("Berapa umur kamu?: "))

if age == 100:
    print("Kamu ketuaan!")
elif age >= 18:
    print("Kamu orang dewasa!")
elif age < 0:
    print("Kamu aja belum lahir!")
else:
    print("Kamu masih anak-anak!")
