--Bagian 1 soal 2
INSERT INTO mahasiswa (nim, nama)
VALUES ('124140123', 'Adelia')
ON CONFLICT DO NOTHING;

INSERT INTO krs (mahasiswa_id, matkul_id, semester)
SELECT m.id, mk.id, 3
FROM mahasiswa m, matkul mk
WHERE m.nim = '124140123'
  AND mk.kode IN ('IF25-22014', 'IF25-21012', 'IF25-21020')
ON CONFLICT DO NOTHING;