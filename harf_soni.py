def harf_soni(matn, harf):
    soni=0
    for belgi in matn:
        if belgi==harf:
            soni+=1
    return soni

print(harf_soni("assalom", "s"))