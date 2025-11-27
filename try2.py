harga = 25000
penjualan = 10
total = 0

for i in range (1, 6):
	print (f"penjualan hari pertama adalah {penjualan} ")
	pendapatan = harga * penjualan
	print (f"pendapatan setiap hari adalah {pendapatan}")
	penjualan = penjualan + 2
	total = total + pendapatan

print (f"pendapatan total adalah {total}")