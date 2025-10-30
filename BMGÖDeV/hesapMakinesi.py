
def hesapla(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            raise ZeroDivisionError("Sıfıra bölme hatası.")
        return a / b
    else:
        raise ValueError("Geçersiz işlem. Kullan: +, -, *, /")

def girdi_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Geçersiz sayı, tekrar deneyin.")

def main():
    print("Basit 4-işlemli hesap makinesi (çıkmak için q yazın).")
    while True:
        s = input("\nİşlem (örnek: 3 + 4) veya q: ").strip()
        if s.lower() == 'q':
            print("Çıkılıyor.")
            break

        # Basit ayrıştırma: "sayı işlem sayı"
        parts = s.split()
        if len(parts) == 3:
            try:
                a = float(parts[0])
                op = parts[1]
                b = float(parts[2])
                sonuc = hesapla(a, b, op)
                # Eğer tam sayı sonucu tam sayı göster
                if sonuc.is_integer():
                    sonuc = int(sonuc)
                print("= ", sonuc)
            except ZeroDivisionError as e:
                print("Hata:", e)
            except ValueError:
                print("Geçersiz giriş. Örnek geçerli format: 12.5 * 3")
        else:
            print("Lütfen 'sayı işlem sayı' formatında girin. (ör: 2 + 2)")

if __name__ == "__main__":
    main()
