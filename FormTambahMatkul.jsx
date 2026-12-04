"use client";
import { useState } from "react";

export default function FormTambahMatkul({ onSukses }) {
  const [kode, setKode] = useState("");
  const [nama, setNama] = useState("");
  const [sks, setSks] = useState("");
  const [fieldErrors, setFieldErrors] = useState({});

  const handleSubmit = async (e) => {
    e.preventDefault();
    setFieldErrors({});

    const res = await fetch("http://127.0.0.1:8000/matkul", {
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
        const namaKolom = err.loc[1];
        if (namaKolom) {
          errors[namaKolom] = err.msg;
        }
      });
      setFieldErrors(errors);
      return;
    }

    if (res.ok) {
      setKode("");
      setNama("");
      setSks("");
      if (onSukses) onSukses();
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <div>
        <label>Kode Mata Kuliah</label>
        <input value={kode} onChange={(e) => setKode(e.target.value)} />
        {fieldErrors.kode && <p style={{ color: "red" }}>{fieldErrors.kode}</p>}
      </div>

      <div>
        <label>Nama Mata Kuliah</label>
        <input value={nama} onChange={(e) => setNama(e.target.value)} />
        {fieldErrors.nama && <p style={{ color: "red" }}>{fieldErrors.nama}</p>}
      </div>

      <div>
        <label>Jumlah SKS</label>
        <input type="number" value={sks} onChange={(e) => setSks(e.target.value)} />
        {fieldErrors.sks && <p style={{ color: "red" }}>{fieldErrors.sks}</p>}
      </div>

      <button type="submit">Simpan Mata Kuliah</button>
    </form>
  );
}