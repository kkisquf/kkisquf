# TODO Найдите количество книг, которое можно разместить на дискете
disk_size=1.44
kb=1024
mb=1024
simbol=4
line=25
page=50
book=100
kolvo= int((disk_size * kb * mb) // (book * line * page * simbol))
print("Количество книг, помещающихся на дискету:", kolvo)
