while True:
    san_tekst = input("San kirgizin: ")
    
    if san_tekst.lower() == 'shiq':
        print("Dastur tamamlandi.")
        break
        
    san = int(san_tekst)
    kvadrat = san ** 2
    print(f"Kirgizilgen sannıń kvadratı: {kvadrat}\n")