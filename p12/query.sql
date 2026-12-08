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

-- Bagian 1 soal 3
SELECT m.nim, m.nama AS mahasiswa, mk.kode, mk.nama AS matkul, mk.sks
FROM krs k
JOIN mahasiswa m ON m.id = k.mahasiswa_id
JOIN matkul mk ON mk.id = k.matkul_id
WHERE k.semester = 3
ORDER BY m.nama, mk.nama;

-- Bagian 1 soal 4
SELECT m.nim, m.nama, SUM(mk.sks) AS total_sks
FROM krs k
JOIN mahasiswa m ON m.id = k.mahasiswa_id
JOIN matkul mk ON mk.id = k.matkul_id
GROUP BY m.id, m.nim, m.nama
HAVING SUM(mk.sks) > 6
ORDER BY total_sks DESC, m.nama;