#The ten metric units im using
terametre = 1000000000000
gigametre = 1000000000
megametre = 1000000
kilometre = 1000
hectometre = 100
dekametre = 10
metre = 1
decimetre = 0.1
centimetre = 0.01
millimetre = 0.001


value_1 = int(input("Enter the value to be converted:"))
unit_1 = str(input("Enter the metric unit of your value:"))
unit_2 = str(input("Enter the unit to be converted to:"))
value_2i = value_1*1   #terametre to terametre
value_2ii = value_1*1000   #terametre to gigametre
value_2iii = value_1*1000000   #terametre to megametre
value_2iv = value_1*1000000000   #terametre to kilometre
value_2v = value_1*10000000000   #terametre to hectometre
value_2vi = value_1*100000000000    #terametre to dekametre
value_2vii = value_1*1000000000000   #terametre to metre
value_2viii = value_1*10000000000000   #terametre to decimetre
value_2ix = value_1*100000000000000   #terametre to centimetre
value_2x = value_1*1000000000000000   #terametre to millimetre
value_2xi = value_1/1000   #gigametre to terametre
value_2xii = value_1*1   #gigametre to gigametre
value_2xiii = value_1*1000   #gigametre to megametre
value_2xiv = value_1*1000000   #gigametre to kilometre
value_2xv = value_1*10000000   #gigametre to hectometre
value_2xvi = value_1*100000000   #gigametre to dekametre
value_2xvii = value_1*1000000000   #gigametre to metre
value_2xviii = value_1*10000000000  #gigametre to decimetre
value_2xix = value_1*100000000000   #gigametre to centimetre
value_2xx = value_1*1000000000000   #gigametre to millimetre
value_2xxi = value_1/1000000   #megametre to terametre
value_2xxii = value_1/1000   #megametre to gigametre
value_2xxiii = value_1/1   #megametre to megametre
value_2xxiv = value_1*1000   #megametre to kilometre
value_2xxv = value_1*10000   #megametre to hectometre
value_2xxvi = value_1*100000   #megametre to dekametre
value_2xxvii = value_1*1000000   #megametre to metre
value_2xxviii = value_1*10000000   #megametre to decimetre
value_2xxix = value_1*100000000   #megametre to centimetre
value_2xxx = value_1*1000000000   #megametre to millimetre
value_2xxxi = value_1/1000000000   #kilometre to terametre
value_2xxxii = value_1/1000000   #kilometre to gigametre
value_2xxxiii = value_1/1000   #kilometre to megametre
value_2xxxiv = value_1*1   #kiloketres to kilometres
value_2xxxv = value_1*10   #kiloketres to hectometre
value_2xxxvi = value_1*100   #kilometre to dekametre
value_2xxxvii = value_1*1000   #kilometre to metre
value_2xxxviii = value_1*10000   #kilometre to decimetre
value_2xxxix = value_1*100000   #kilometre to centimetre
value_2xl = value_1*1000000   #kilometre to millimetre
value_2xli =  value_1/10000000000   #hectometre to terametre
value_2xlii = value_1/10000000   #hectometre to gigametre
value_2xliii = value_1/10000   #hectometre to gigametre
value_2xliv = value_1/10   #hectometre to kilometre
value_2xlv = value_1*1   #hectometre to hectometre
value_2xlvi = value_1*10   #hectometre to dekametre
value_2xlvii = value_1*100   #hectometre to metre
value_2xlviii = value_1*1000   #hectometre to decimetre
value_2xlix = value_1*10000   #hectometre to centimetre
value_2l = value_1*100000   #hectometre to millimetre
value_2li = value_1/100000000000   #dekametre to terametre
value_2lii = value_1/100000000   #dekametre to gigametre
value_2liii = value_1/100000   #dekametre to megametre
value_2liv = value_1/100   #dekametre to kilometre
value_2lv = value_1/10   #dekametre to hectometre
value_2lvi = value_1*1   #dakametre to dekametre
value_2lvii = value_1*10   #dekametre to metre
value_2lviii = value_1*100   #dekametre to decimetre
value_2lix = value_1*1000   #dekametre to centimetre
value_2lx = value_1*10000   #dekametre to millimetre
value_2lxi = value_1/1000000000000   #metre to terametre
value_2lxii = value_1/1000000000   #metre to gigametre
value_2lxiii = value_1/1000000   #metre to megametre
value_2lxiv = value_1/1000   #metre to kilometre
value_2lxv = value_1/100   #metre to hectometre
value_2lxvi = value_1/10   #metre to dekametre
value_2lxvii = value_1*1   #metre to metre
value_2lxviii = value_1*10   #metre to decimetre
value_2lxix = value_1*100   #metre to centimetre
value_2lxx = value_1*1000   #metre to millimetre
value_2lxxi = value_1/10000000000000   #decimetre to terametre
value_2lxxii = value_1/10000000000   #decimetre to gigametre
value_2lxxiii = value_1/10000000   #decimetre to megametre
value_2lxxiv = value_1/10000   #decimetre to kilometre
value_2lxxv = value_1/1000   #decimetre to hectometre
value_2lxxvi = value_1/100   #decimetre to dekametre
value_2lxxvii = value_1/10   #decimetre to metre
value_2lxxviii = value_1*1   #decimetre to decimetre
value_2lxxix = value_1*10   #decimetre to centimetre
value_2lxxx = value_1*100   #decimetre to millimetre
value_2lxxxi = value_1/100000000000000   #centimetre to terametre
value_2lxxxii = value_1/100000000000   #centimetre to gigametre
value_2lxxxiii = value_1/100000000   #centimetre to megametre
value_2lxxxiv = value_1/100000   #centimetre to kilometre
value_2lxxxv = value_1/10000   #centimetre to hectometre
value_2lxxxvi = value_1/1000   #centimetre to dekametre
value_2lxxxvii = value_1/100   #centimetre to metre
value_2lxxxviii = value_1/10   #centimetre to decimetre
value_2lxxxix = value_1*1   #centimetre to centimetre
value_2xc = value_1* 10   #centimetre to millimetre
value_2xci = value_1/1000000000000000   #millimetre to terametre
value_2xcii = value_1/1000000000000   #millimetre to gigametre
value_2xciii = value_1/1000000000   #millimetre to megametre
value_2xciv = value_1/1000000   #millimetre to kilometre
value_2xcv = value_1/100000   #millimetre to hectometre
value_2xcvi = value_1/10000   #millimetre to dekametre
value_2xcvii = value_1/1000   #millimetre to metre
value_2xcviii = value_1/100   #millimetre to  decimetre
value_2xcix = value_1/10   #millimetre to centimetre
value_2c = value_1*1   #millimetre to millimetre

if unit_1 == "terametre" and unit_2 == "terametre":
    print(value_2i); print(unit_2)

elif unit_1 == "terametre" and unit_2 == "gigametre":
    print(value_2ii); print(unit_2)

elif unit_1 == "terametre" and unit_2 == "megametre":
    print(value_2iii); print(unit_2)

elif unit_1 == "terametre" and unit_2 == "kilometre":
    print(value_2iv); print(unit_2)

elif unit_1 == "terametre" and unit_2 == "hectometre":
    print(value_2v); print(unit_2)

elif unit_1 == "terametre" and unit_2 == "dekametre":
    print(value_2vi); print(unit_2)

elif unit_1 == "terametre" and unit_2 == "metre":
    print(value_2vii); print(unit_2)

elif unit_1 == "terametre" and unit_2 == "decimetre":
    print(value_2viii); print(unit_2)

elif unit_1 == "terametre" and unit_2 == "centimetre":
    print(value_2ix); print(unit_2)

elif unit_1 == "terametre" and unit_2 == "millimetre":
    print(value_2x); print(unit_2)

elif unit_1 == "gigametre" and unit_2 == "terametre":
    print(value_2xi); print(unit_2)

elif unit_1 == "gigametre" and unit_2 == "gigametre":
    print(value_2xii); print(unit_2)

elif unit_1 == "gigametre" and unit_2 == "megametre":
    print(value_2xiii); print(unit_2)

elif unit_1 == "gigametre" and unit_2 == "kilometre":
    print(value_2xiv); print(unit_2)

elif unit_1 == "gigametre" and unit_2 == "hectometre":
    print(value_2xv); print(unit_2)

elif unit_1 == "gigametre" and unit_2 == "dekametre":
    print(value_2xvi); print(unit_2)

elif unit_1 == "gigametre" and unit_2 == "metre":
    print(value_2xvii); print(unit_2)

elif unit_1 == "gigametre" and unit_2 == "decimetre":
    print(value_2xviii); print(unit_2)

elif unit_1 == "gigametre" and unit_2 == "centimetre":
    print(value_2xix); print(unit_2)

elif unit_1 == "gigametre" and unit_2 == "millimetre":
    print(value_2xx); print(unit_2)

elif unit_1 == "megametre" and unit_2 == "terametre":
    print(value_2xxi); print(unit_2)

elif unit_1 == "megametre" and unit_2 == "gigametre":
    print(value_2xxii); print(unit_2)

elif unit_1 == "megametre" and unit_2 == "megametre":
    print(value_2xxiii); print(unit_2)

elif unit_1 == "megametre" and unit_2 == "kilometre":
    print(value_2xxiv); print(unit_2)

elif unit_1 == "megametre" and unit_2 == "hectometre":
    print(value_2xxv); print(unit_2)

elif unit_1 == "megametre" and unit_2 == "dekametre":
    print(value_2xxvi); print(unit_2)

elif unit_1 == "megametre" and unit_2 == "metre":
    print(value_2xxvii); print(unit_2)

elif unit_1 == "megametre" and unit_2 == "decimetre":
    print(value_2xxviii); print(unit_2)

elif unit_1 == "megametre" and unit_2 == "centimetre":
    print(value_2xxix); print(unit_2)

elif unit_1 == "megametre" and unit_2 == "millimetre":
    print(value_2xxx); print(unit_2)

elif unit_1 == "kilometre" and unit_2 == "terametre":
    print(value_2xxxi); print(unit_2)

elif unit_1 == "kilometre" and unit_2 == "gigametre":
    print(value_2xxxii); print(unit_2)

elif unit_1 == "kilometre" and unit_2 == "megametre":
    print(value_2xxxiii); print(unit_2)

elif unit_1 == "kilometre" and unit_2 == "kilometre":
    print(value_2xxxiv); print(unit_2)

elif unit_1 == "kilometre" and unit_2 == "hectometre":
    print(value_2xxxv); print(unit_2)

elif unit_1 == "kilometre" and unit_2 == "dekametre":
    print(value_2xxxvi); print(unit_2)

elif unit_1 == "kilometre" and unit_2 == "metre":
    print(value_2xxxvii); print(unit_2)

elif unit_1 == "kilometre" and unit_2 == "decimetre":
    print(value_2xxxviii); print(unit_2)

elif unit_1 == "kilometre" and unit_2 == "centimetre":
    print(value_2xxxix); print(unit_2)

elif unit_1 == "kilometre" and unit_2 == "millimetre":
    print(value_2xl); print(unit_2)

elif unit_1 == "hectometre" and unit_2 == "terametre":
    print(value_2xli); print(unit_2)

elif unit_1 == "hectometre" and unit_2 == "gigametre":
    print(value_2xlii); print(unit_2)

elif unit_1 == "hectometre" and unit_2 == "megametre":
    print(value_2xliii); print(unit_2)

elif unit_1 == "hectometre" and unit_2 == "kilometre":
    print(value_2xliv); print(unit_2)

elif unit_1 == "hectometre" and unit_2 == "hectometre":
    print(value_2xlv); print(unit_2)

elif unit_1 == "hectometre" and unit_2 == "dekametre":
    print(value_2xlvi); print(unit_2)

elif unit_1 == "hectometre" and unit_2 == "metre":
    print(value_2xlvii); print(unit_2)

elif unit_1 == "hectometre" and unit_2 == "decimetre":
    print(value_2xlviii); print(unit_2)

elif unit_1 == "hectometre" and unit_2 == "centimetre":
    print(value_2xlix); print(unit_2)

elif unit_1 == "hectometre" and unit_2 == "millimetre":
    print(value_2l); print(unit_2)

elif unit_1 == "dekametre" and unit_2 == "terametre":
    print(value_2li); print(unit_2)

elif unit_1 == "dekametre" and unit_2 == "gigametre":
    print(value_2lii); print(unit_2)

elif unit_1 == "dekametre" and unit_2 == "megametre":
    print(value_2lii); print(unit_2)

elif unit_1 == "dekametre" and unit_2 == "kilometre":
    print(value_2liv); print(unit_2)

elif unit_1 == "dekametre" and unit_2 == "hectometre":
    print(value_2lv); print(unit_2)

elif unit_1 == "dekametre" and unit_2 == "dekametre":
    print(value_2lvi); print(unit_2)

elif unit_1 == "dekametre" and unit_2 == "metre":
    print(value_2lvii); print(unit_2)

elif unit_1 == "dekametre" and unit_2 == "decimetre":
    print(value_2lviii); print(unit_2)

elif unit_1 == "dekametre" and unit_2 == "centimetre":
    print(value_2lix); print(unit_2)

elif unit_1 == "dekametre" and unit_2 == "millimetre":
    print(value_2lx); print(unit_2)

elif unit_1 == "metre" and unit_2 == "terametre":
    print(value_2lxi); print(unit_2)

elif unit_1 == "metre" and unit_2 == "gigametre":
    print(value_2lxii); print(unit_2)

elif unit_1 == "metre" and unit_2 == "megametre":
    print(value_2lxiii); print(unit_2)

elif unit_1 == "metre" and unit_2 == "kilometre":
    print(value_2lxiv); print(unit_2)

elif unit_1 == "metre" and unit_2 == "hectometre":
    print(value_2lxv); print(unit_2)

elif unit_1 == "metre" and unit_2 == "dekametre":
    print(value_2lxvi); print(unit_2)

elif unit_1 == "metre" and unit_2 == "metre":
    print(value_2lxvii); print(unit_2)

elif unit_1 == "metre" and unit_2 == "decimetre":
    print(value_2lxviii); print(unit_2)

elif unit_1 == "metre" and unit_2 == "centimetre":
    print(value_2lxix); print(unit_2)

elif unit_1 == "metre" and unit_2 == "millimetre":
    print(value_2lxx); print(unit_2)

elif unit_1 == "decimetre" and unit_2 == "terametre":
    print(value_2lxxi); print(unit_2)

elif unit_1 == "decimetre" and unit_2 == "gigametre":
    print(value_2lxxii); print(unit_2)

elif unit_1 == "decimetre" and unit_2 == "megametre":
    print(value_2lxxiii); print(unit_2)

elif unit_1 == "decimetre" and unit_2 == "kilometre":
    print(value_2lxxiv); print(unit_2)

elif unit_1 == "decimetre" and unit_2 == "hectometre":
    print(value_2lxxv); print(unit_2)

elif unit_1 == "decimetre" and unit_2 == "dekametre":
    print(value_2lxxvi); print(unit_2)

elif unit_1 == "decimetre" and unit_2 == "metre":
    print(value_2lxxvii); print(unit_2)

elif unit_1 == "decimetre" and unit_2 == "decimetre":
    print(value_2lxxviii); print(unit_2)

elif unit_1 == "decimetre" and unit_2 == "centimetre":
    print(value_2lxxix); print(unit_2)

elif unit_1 == "decimetre" and unit_2 == "millimetre":
    print(value_2lxxx); print(unit_2)

elif unit_1 == "centimetre" and unit_2 == "terametre":
    print(value_2lxxxi); print(unit_2)

elif unit_1 == "centimetre" and unit_2 == "gigametre":
    print(value_2lxxxii); print(unit_2)

elif unit_1 == "centimetre" and unit_2 == "megametre":
    print(value_2lxxxiii); print(unit_2)

elif unit_1 == "centimetre" and unit_2 == "kilometre":
    print(value_2lxxxiv); print(unit_2)

elif unit_1 == "centimetre" and unit_2 == "hectometre":
    print(value_2lxxxv); print(unit_2)

elif unit_1 == "centimetre" and unit_2 == "dekametre":
    print(value_2lxxxvi); print(unit_2)

elif unit_1 == "centimetre" and unit_2 == "metre":
    print(value_2lxxxvii); print(unit_2)

elif unit_1 == "centimetre" and unit_2 == "decimetre":
    print(value_2lxxxviii); print(unit_2)

elif unit_1 == "centimetre" and unit_2 == "centimetre":
    print(value_2lxxxix); print(unit_2)

elif unit_1 == "centimetre" and unit_2 == "millimetre":
    print(value_2xc); print(unit_2)

elif unit_1 == "millimetre" and unit_2 == "terametre":
    print(value_2xci); print(unit_2)
 
elif unit_1 == "millimetre" and unit_2 == "gigametre":
    print(value_2xcii); print(unit_2)

elif unit_1 == "millimetre" and unit_2 == "megametre":
    print(value_2xciii); print(unit_2)

elif unit_1 == "millimetre" and unit_2 == "kilometre":
    print(value_2xciv); print(unit_2)

elif unit_1 == "millimetre" and unit_2 == "hectometre":
    print(value_2xcv); print(unit_2)

elif unit_1 == "millimetre" and unit_2 == "dekametre":
    print(value_2xcvi); print(unit_2)

elif unit_1 == "millimetre" and unit_2 == "metre":
    print(value_2xcvii); print(unit_2)

elif unit_1 == "millimetre" and unit_2 == "decimetre":
    print(value_2xcviii); print(unit_2)

elif unit_1 == "millimetre" and unit_2 == "centimetre":
    print(value_2xcix); print(unit_2)

elif unit_1 == "millimetre" and unit_2 == "millimetre":
    print(value_2c); print(unit_2)