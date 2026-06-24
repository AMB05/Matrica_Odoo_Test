# Matrica Odoo 17 Community Technical Test Package

Repository ini berisi 4 module Odoo 17 Community:

1. `matrica_crm_extension`
2. `matrica_school_management`
3. `matrica_sale_purchase_report_xlsx`
4. `matrica_api_log`

## Urutan instalasi yang disarankan
1. Install `matrica_crm_extension`
2. Install `matrica_school_management`
3. Install `matrica_sale_purchase_report_xlsx`
4. Install `matrica_api_log`

## Catatan
- Module report Excel menggunakan `xlsxwriter`.
- Module API menggunakan Bearer Token.
- Semua kode ditulis dengan Odoo versi 17.0 Community Edition.

## Cara setup
1. Copy seluruh folder module ke custom addons path Odoo.
2. Pastikan addons path sudah terbaca oleh Odoo.
3. Restart service Odoo.
4. Aktifkan developer mode.
5. Update Apps List.
6. Install module sesuai urutan di atas.

## Cara penggunaan ringkas

### CRM Extension
- Buka CRM Pipeline.
- Isi field pelanggan baru, segment pelanggan, segment product.
- Jika memilih `Swasta Lainnya`, field segment lainnya akan muncul.
- Task progress berada pada tab khusus di form pipeline.
- Master data Segment Product ada di menu:
  `CRM > Configuration > Segment Product`

### School Management
- Buka module school.
- Kelola Guru, Kelas, Siswa, Mata Pelajaran, dan Jadwal.
- Gunakan button print pada data siswa untuk kartu siswa.

### Sale & Purchase Excel Report
- Buka module excel report.
- Isi tanggal awal dan akhir.
- Klik Generate Excel.
- File akan tersedia di field download wizard.

### API Log
- Buka configuratio lalu cari Generatae API Token.


