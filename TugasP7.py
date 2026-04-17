def fibonacci(N):
    if N <= 1:
        return N 
    else:

        return fibonacci(N-2) + fibonacci(N-1)

def main():
    while True:
        print("\nmenu pilihan")
        print("1. Barisan Fibonacci")
        print("2. M Kali N")
        print("0. Keluar")
        
        pilihan = input("Pilih Menu : ")

        if pilihan == '1':
            n_suku = int(input("Masukkan Jumlah Suku : "))
            print(f"barisan fibonacci sebanyak {n_suku} suku :")
            
            hasil = []
            for i in range(1, n_suku + 1):
                hasil.append(str(fibonacci(i)))
            
            print(", ".join(hasil))

        elif pilihan == '2':
            m = int(input("Masukkan Suatu Bilangan Bulat : "))
            n = int(input("Masukkan Suatu Bilangan Pengali : "))
            print(f"Hasil {m} x {n} = {m * n}")

        elif pilihan == '0':
            print("S E L E S A I")
            break
        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    main()