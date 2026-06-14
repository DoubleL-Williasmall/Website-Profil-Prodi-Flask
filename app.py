from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    nama_prodi = "ilmu Komputer"

    return render_template(
        "home.html",
        prodi=nama_prodi
    )


# bagian profil
@app.route("/profil")
def profil():

    deskripsi = "Program Studi Ilmu Komputer merupakan program studi yang mempelajari pengembangan perangkat lunak, basis data, jaringan komputer, kecerdasan buatan, dan teknologi informasi untuk menghasilkan lulusan yang kompeten dan siap menghadapi perkembangan teknologi."

    visi = "Menjadi program studi unggul dalam bidang Ilmu Komputer yang menghasilkan lulusan kompeten, inovatif, dan berdaya saing global."

    misi = [
    "Menyelenggarakan pendidikan berkualitas di bidang Ilmu Komputer.",
    "Melaksanakan penelitian yang mendukung perkembangan teknologi informasi.",
    "Melaksanakan pengabdian kepada masyarakat berbasis teknologi.",
    "Menjalin kerja sama dengan institusi pendidikan dan industri."
    ]

    
    return render_template(
        "profil.html",
        deskripsi=deskripsi,
        visi=visi,
        misi=misi
        )


# bagian dosen
@app.route("/dosen")
def dosen(): 

    daftar_dosen = [
            {
        "nama": "Dr. Zaki",
        "bidang": "Pemrograman"
    },
    {
        "nama": "Dr. Amin",
        "bidang": "Basis data"
    },
    {
        "nama": "Dr. Siti",
        "bidang": "Kecerdasan Buatan"
    }
    ]


    return render_template(
        "dosen.html",
        dosen=daftar_dosen
        )


# bagian data mahasiswa
@app.route("/mahasiswa")
def mahasiswa():

    daftar_mahasiswa = [
        {"nama": "Andi", "semester": 2, "status": "Aktif"},
        {"nama": "Budi", "semester": 4, "status": "Cuti"},
        {"nama": "Citra", "semester": 6, "status": "Aktif"},
        {"nama": "Dinda", "semester": 2, "status": "Aktif"},
        {"nama": "Eko", "semester": 4, "status": "Cuti"},
        {"nama": "Farhan", "semester": 2, "status": "Aktif"},
        {"nama": "Gina", "semester": 6, "status": "Aktif"},
        {"nama": "Hana", "semester": 4, "status": "Cuti"},
        {"nama": "Indra", "semester": 2, "status": "Aktif"},
        {"nama": "Joko", "semester": 4, "status": "Tidak Aktif"}
    ]

    return render_template(
        "mahasiswa.html",
        mahasiswa=daftar_mahasiswa
    )

if __name__ == "__main__":
    app.run(debug=True)