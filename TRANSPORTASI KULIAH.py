print("Cek Kondisi Cuaca")
cuaca = input("apakah cuaca cerah ?: ")

if cuaca == "yes" or cuaca == "iya" or cuaca == "benar" or cuaca == "ya" :
  print('naik motor')
elif cuaca == "no" or cuaca == "tidak" :
  hujan = input("Hujan ringan ?: ")
  if hujan == "yes" or hujan == "iya" :
      print("naik gojek")
      print("sampai tujuan")
  elif hujan == "no" or hujan == "tidak" :
      print("hujan deras dan banjir")
      print("kuliah online")