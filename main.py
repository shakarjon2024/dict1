a = {'ism': 'Ali', 'yosh': 20}
b = {'kurs': 2, 'yosh': 21}
a.update(b)
print(a)  



baholar = {'Ali': 85, 'Vali': 92, 'Sardor': 78}
saralangan = dict(sorted(baholar.items(), key=lambda x: x[1]))
print(saralangan)  



talaba = {'ism': 'Oybek'}
yoshi = talaba.get('yosh', 18)
print(yoshi)  




from collections import defaultdict
matn = "salom salom dunyo salom"
sozlar = matn.split()
chastota = defaultdict(int)
for soz in sozlar:
    chastota[soz] += 1
print(dict(chastota))  
