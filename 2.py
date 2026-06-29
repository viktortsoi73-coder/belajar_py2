def kerja(nama, jam):
    if jam > 7:
        return f"{nama}: yah masuk kerja jir"
    else:
        return f"{nama}:lanjut tidur lah"

print(kerja("nirmala", 3))
print(kerja("atma", 8))
