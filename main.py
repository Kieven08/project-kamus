meme_dict = {
            "CRINGE": "Sesuatu yang sangat aneh atau memalukan",
            "LOL": "Tanggapan umum terhadap sesuatu yang lucu",
            }



word = input("Ketik kata yang tidak Kamu mengerti (gunakan huruf kapital semua!): ")

if word in meme_dict.keys():
    print(meme_dict['LOL'])
    print(meme_dict['CRINGE'])
    
    
    # Apa yang harus kita lakukan jika kata itu ditemukan?
    
else:
    print("Kata ini tidak tersedia maaf")
    # Apa yang harus kita lakukan jika kata itu tidak ditemukan?
