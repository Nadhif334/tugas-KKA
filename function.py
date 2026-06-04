# def salam(nama):
    #     print("Halo", nama)
#     Salam("TB")

# def data(nama, umur):
#     print("nama", nama):
#     print("umur", umur)
#     data("nia", 17)

# def tambah(a, b):
#     return a + b
# hasil = tambah (5, 3)
# print(hasil)

# def luas persegi(s):
#     return s * s
# hasil = luas persegi(4)
# print(hasil + 10)

# def hitung gaji(gaji_pokok, bonus):
#     return gaji_pokok + bonus

# gaji_nia = hitung_gaji(3000000, 500000)
# pajak = gaji_nia * 0.1

# print("gaji bersih", gaji_nia - pajak)

# def rata_rata(nilai1, nilai2, nilai3):
#     return (nilai1 + nila2 + nilai3) /3

# hasil = rata_rata(80, 90, 100)
# print("Rata-rata")

# def login(usename, pasword):
#     if username == "admin" and pasword == "123":
#         return"login"
#     else
#     return"login Gagal"

# print(login("admin", "123"))
# print(login("admin", "456"))

hp_prices = []

def Display_menu():
    print("")

def lihat_data():
    print("\nData Hrga Hp:")
    
    
    if not hp_prices:
        print("TidakAda Data")
        return
    
    for hp, harga in hp_prices:
        print(f"-{hp}:  Rp")
        
        
def main():
    while True:
        Display_menu()
        
        choice = input("pilih menu (1-6)")
        
        if choice == '1':
          def lihat_detail():
              print("detail") 
        elif choice =='6':
            print("Terima Kaih! Program selesai.")
            break
        else:
            print("Pilihan tidak valid. silahkan pilih lagi.")
            
main() 