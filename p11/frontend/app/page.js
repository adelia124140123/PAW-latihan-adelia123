"use client";
import { useEffect, useState } from "react";

const API = "http://localhost:8000";

export default function Beranda() {
  const [daftar, setDaftar] = useState([]);
  const [form, setForm] = useState({ kode: "", nama: "", sks: "" });
  const [galat, setGalat] = useState({});
  const [pesan, setPesan] = useState("");

  async function muat() {
    const r = await fetch(`${API}/matkul`);
    setDaftar(await r.json());
  }

  useEffect(() => {
    muat();
  }, []);

  function ubah(e) {
    setForm({ ...form, [e.target.name]: e.target.value });
  }

  async function kirim(ev) {
    ev.preventDefault();
    setGalat({});
    setPesan("");

    const r = await fetch(`${API}/matkul`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        kode: form.kode,
        nama: form.nama,
        sks: Number(form.sks),
      }),
    });

    if (r.status === 422) {
      const d = await r.json();
      const baru = {};
      for (const item of d.detail) {
        baru[item.loc[item.loc.length - 1]] = item.msg;
      }
      setGalat(baru);
      return;
    }
    if (r.status === 409) {
      const d = await r.json();
      setGalat({ kode: d.detail });
      return;
    }
    if (r.ok) {
      setPesan("Mata kuliah berhasil ditambahkan");
      setForm({ kode: "", nama: "", sks: "" });
      muat();
    }
  }

  return (
    <main style={{ padding: 24 }}>
      <h1>Mata kuliah</h1>

      <ul>
        {daftar.map((m) => (
          <li key={m.id}>
            {m.kode} - {m.nama} ({m.sks} SKS)
          </li>
        ))}
      </ul>

      <h2>Tambah mata kuliah</h2>
      <form onSubmit={kirim}>
        <div>
          <input name="kode" placeholder="Kode" value={form.kode} onChange={ubah} />
          {galat.kode && <p style={{ color: "red" }}>{galat.kode}</p>}
        </div>
        <div>
          <input name="nama" placeholder="Nama" value={form.nama} onChange={ubah} />
          {galat.nama && <p style={{ color: "red" }}>{galat.nama}</p>}
        </div>
        <div>
          <input name="sks" placeholder="SKS" value={form.sks} onChange={ubah} />
          {galat.sks && <p style={{ color: "red" }}>{galat.sks}</p>}
        </div>
        <button type="submit">Tambah</button>
      </form>
      {pesan && <p style={{ color: "green" }}>{pesan}</p>}
    </main>
  );
}