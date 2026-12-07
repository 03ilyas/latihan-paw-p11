"use client";
import { useEffect, useState } from "react";
import KartuMatkul from "../components/KartuMatkul";

const API_URL = "http://127.0.0.1:8000/matkul";

export default function Beranda() {
  const [daftarMatkul, setDaftarMatkul] = useState([]);
  const [kode, setKode] = useState("");
  const [nama, setNama] = useState("");
  const [sks, setSks] = useState("");
  const [fieldErrors, setFieldErrors] = useState({});

  const muatMatkul = async () => {
    try {
      const res = await fetch(API_URL);
      if (res.ok) {
        const data = await res.json();
        setDaftarMatkul(data);
      }
    } catch (err) {
      console.error("Gagal memuat data mata kuliah:", err);
    }
  };

  useEffect(() => {
    muatMatkul();
  }, []);

  const handleTambah = async (e) => {
    e.preventDefault();
    setFieldErrors({});

    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        kode,
        nama,
        sks: sks === "" ? "" : Number(sks),
      }),
    });

    if (res.status === 422) {
      const data = await res.json();
      const errors = {};
      data.detail.forEach((err) => {
        const kolom = err.loc[1];
        if (kolom) errors[kolom] = err.msg;
      });
      setFieldErrors(errors);
      return;
    }

    if (res.status === 409) {
      const data = await res.json();
      setFieldErrors({ kode: data.detail });
      return;
    }

    if (res.ok) {
      setKode("");
      setNama("");
      setSks("");
      muatMatkul();
    }
  };

  const handleHapus = async (kodeMatkul) => {
    const res = await fetch(`${API_URL}/${kodeMatkul}`, { method: "DELETE" });
    if (res.ok) muatMatkul();
  };

  return (
    <main style={{ maxWidth: 640, margin: "2rem auto", fontFamily: "sans-serif" }}>
      <h1>Mata Kuliah KRS</h1>

      <form onSubmit={handleTambah} style={{ display: "grid", gap: "0.75rem", marginBottom: "2rem" }}>
        <div>
          <input
            placeholder="Kode (misal: IF25-40410)"
            value={kode}
            onChange={(e) => setKode(e.target.value)}
          />
          {fieldErrors.kode && <p style={{ color: "red", margin: "4px 0" }}>{fieldErrors.kode}</p>}
        </div>

        <div>
          <input
            placeholder="Nama Mata Kuliah"
            value={nama}
            onChange={(e) => setNama(e.target.value)}
          />
          {fieldErrors.nama && <p style={{ color: "red", margin: "4px 0" }}>{fieldErrors.nama}</p>}
        </div>

        <div>
          <input
            type="number"
            placeholder="SKS (1-6)"
            value={sks}
            onChange={(e) => setSks(e.target.value)}
          />
          {fieldErrors.sks && <p style={{ color: "red", margin: "4px 0" }}>{fieldErrors.sks}</p>}
        </div>

        <button type="submit">Tambah Mata Kuliah</button>
      </form>

      <div>
        {daftarMatkul.map((m) => (
          <div key={m.kode} style={{ marginBottom: "1rem" }}>
            <KartuMatkul matkul={m} />
            <button onClick={() => handleHapus(m.kode)}>Hapus</button>
          </div>
        ))}
      </div>
    </main>
  );
}