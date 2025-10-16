#Input
suhu = float (input("inputkan besaran suhu :"))
format_suhu = input("format suhu (c/f/k) :")
z = input("konversi suhu (c/f/k) :")
hasil = ""

#proses
if(format_suhu == z) :
    hasil = f'{suhu} {format_suhu.upper()}'

# x adalah suhu
# y adalah format suhu
# z adalah konversi suhu
def konversiSuhu(x, y, z) :
    global hasil
    # cek kondisi untuk celcius ke fahrenheit
    if y == 'c' and z == 'f' :
            f =(9/5) *x + 32
            hasil = f'{f}{z.upper()}'
    # cek kondisi untuk celcius ke kelvin
    if y == 'c' and z == 'k' :
         k = x + 273.15
         hasil = f'{k}{z.upper()}'
    if y == 'f' and z == 'c' :
         c = (x - 32) * (5/9)
         hasil = f'{k}{z.upper()}'
    if y == 'f' and z == 'k' :
         k = (5/9) * x + 459.69
         hasil = f'{k}{z.upper()}'
    if y == 'k' and z == 'c' :
         c = x - 273.15
         hasil = f'{c}{z.upper()}'
    if y == 'k' and z == 'f' :
         f = (x - 273.15) * (9/5) + 32
         hasil = f'{f}{z.upper()}'
    else: 
         hasil = "konversi nilai tidak valid"

konversiSuhu(suhu, format_suhu, konversiSuhu)

#output
print(hasil)