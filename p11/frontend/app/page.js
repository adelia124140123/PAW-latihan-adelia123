"use client";
import { useEffect, useState } from "react";

export default function Beranda() {
  const [pesan, setPesan] = useState("Memuat...");

  useEffect(() => {
    fetch("http://localhost:8000/")
      .then((r) => r.json())
      .then((d) => setPesan(d.pesan))
      .catch(() => setPesan("Gagal terhubung ke server"));
  }, []);

  return (
    <main>
      <h1>Mata kuliah</h1>
      <p>{pesan}</p>
    </main>
  );
}