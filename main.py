path = 'assets/Data.txt'

def dataRender():
    try:
        with open(path, 'r') as file:
            barisan = file.readlines()

        data = {
            'Nama':[],
            'NIM':{},
            'Prodi':'',
            'Alamat':'',
            'Mata Kuliah':[]
        }

        for baris in barisan:
            baris = baris.strip()
            if baris.startswith('Nama_Mahasiswa:'):
                daftar_nama = baris.split(': ')[1].split(', ')
                data['Nama'] = [namaChar.strip() for namaChar in daftar_nama]

            elif baris.startswith('Prodi:'):
                data['Prodi'] = baris.split(': ')[1]

            elif baris.startswith('Alamat:'):
                data['Alamat'] = baris.split(': ')[1]

            elif baris.startswith('Mata_Kuliah:'):
                daftarDict = baris.split(': ')[1].split(', ')
                data['Mata Kuliah'] = [dicti.strip() for dicti in daftarDict]

            elif ':' in baris and not baris.startswith(('Nama_Mahasiswa', 'Prodi', 'Alamat', 'Mata_Kuliah', 'NIM')):
                potongan = baris.split(': ')
                if len(potongan) == 2:
                    nama = potongan[0].strip()
                    nim = potongan[1].strip()
                    if nim:
                        data['NIM'][nama] = nim

        return data
    except:
        print('File tidak ditemukan :(')

def crawlData(search, data):
    if search in data['Nama']:
        print('Nama:', search)
        print(f"NIM: {data['NIM'].get(search, 'Tidak Ditemukan')}")
        print(f"Prodi: {data['Prodi']}")
        print(f"Alamat: {data['Alamat']}")
        print('Mata Kuliah:')
        for dicti in data['Mata Kuliah']:
            print('\t' + dicti)
    else:
        print('Maaf data tidak ditemukan :(')

data = dataRender()

if data is None:
    print("Tidak dapat melanjutkan karena data tidak loaded.")
else:
    while True:
        nama_input = input('Masukkan nama mahasiswa: ').strip()
   
        if not nama_input:
            print('Nama tidak boleh kosong!')
            continue

        crawlData(nama_input, data)