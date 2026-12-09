"use client";
import { useRef, useState } from "react";

const API = "http://localhost:8000";

export default function Ringkas() {
  const [teks, setTeks] = useState("");         // isi kotak masukan
  const [memuat, setMemuat] = useState(false);  // sedang menunggu AI?
  const [poin, setPoin] = useState("");         // hasil ringkasan, bisa diedit
  const [kategori, setKategori] = useState("");
  const [galat, setGalat] = useState("");
  const kendali = useRef(null);                 // menyimpan AbortController

  async function ringkas() {
    kendali.current = new AbortController();
    setMemuat(true);
    setGalat("");
    setPoin("");
    setKategori("");
    try {
      const r = await fetch(`${API}/ringkas`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: kendali.current.signal,
      });
      if (!r.ok) throw new Error(String(r.status));
      const data = await r.json();
      setPoin(data.poin.join("\n"));
      setKategori(data.kategori);
    } catch (e) {
      if (e.name === "AbortError") return;      // dibatalkan pengguna, bukan galat
      if (e.message === "502") setGalat("Jawaban AI tidak sesuai format. Coba lagi.");
      else if (e.message === "503") setGalat("Layanan AI belum bisa dihubungi. Coba lagi nanti.");
      else if (e.message === "422") setGalat("Teks terlalu pendek atau terlalu panjang.");
      else setGalat("Server tidak bisa dihubungi. Pastikan server FastAPI menyala, lalu coba lagi.");
    } finally {
      setMemuat(false);                         // selalu dijalankan
    }
  }

  function batalkan() {
    kendali.current?.abort();
  }

  return (
    <main style={{ maxWidth: 640, margin: "2rem auto", padding: "0 1rem" }}>
      <h1>Ringkas pengumuman</h1>

      <textarea
        rows={8}
        style={{ width: "100%" }}
        value={teks}
        onChange={(e) => setTeks(e.target.value)}
        placeholder="Tempel pengumuman di sini (minimal 50 karakter)"
      />

      <div style={{ marginTop: 8 }}>
        <button onClick={ringkas} disabled={memuat}>Ringkas</button>{" "}
        {memuat && <button onClick={batalkan}>Batalkan</button>}
      </div>

      {memuat && <p role="status">Meringkas… biasanya 5 sampai 15 detik.</p>}

      {galat && <p role="alert" style={{ color: "crimson" }}>{galat}</p>}

      {poin && (
        <section style={{ marginTop: 16 }}>
          <p><strong>Dibuat AI</strong>, periksa sebelum dipakai. Kategori: {kategori}</p>
          <textarea
            rows={6}
            style={{ width: "100%" }}
            value={poin}
            onChange={(e) => setPoin(e.target.value)}
          />
        </section>
      )}
    </main>
  );
}