#!/usr/bin/env python3
"""Konektor BelajarPedia -> Backblaze B2 (bucket privat belajarpedia-data).

Mode:
- issue : ambil lampiran GitHub Issue (user-attachments) -> pending/<nomor-issue>/
- tes   : upload satu file teks kecil -> pending/tes-<run-id>/ (workflow_dispatch)
- pindah: pending/<nomor-issue>/ -> published/<nomor-issue>/ (copy terverifikasi, lalu asal dihapus)
- dataset: batch 1 ke published/dataset-1000/
- datasetN: batch N (file dataset/batchN/) ke published/dataset-1000-N/

Batas aman: total isi bucket tidak boleh melewati 9 GiB, supaya tetap di
bawah jatah gratis 10GB pertama Backblaze B2. Maks 50 MiB per file lampiran.
Kunci B2 hanya dibaca dari env (GitHub Actions secrets); tidak ada nilai
rahasia yang ditulis di repo ini.
"""
import json
import os
import re
import sys
import tempfile
import traceback
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

BATAS_AMAN_BYTES = 9 * 1024 ** 3
MAKS_PER_FILE = 50 * 1024 ** 2
EKSTENSI_BOLEH = {
    ".txt", ".md", ".csv", ".json", ".jsonl", ".pdf", ".png", ".jpg",
    ".jpeg", ".gif", ".webp", ".zip", ".mp3", ".mp4", ".docx", ".xlsx",
    ".pptx", ".odt", ".gz",
}
CONTENT_TYPE_EXT = {
    "image/png": ".png", "image/jpeg": ".jpg", "image/gif": ".gif",
    "image/webp": ".webp", "application/pdf": ".pdf", "text/plain": ".txt",
    "text/markdown": ".md", "application/json": ".json",
    "application/zip": ".zip", "audio/mpeg": ".mp3", "video/mp4": ".mp4",
}


def log(pesan):
    print(pesan, flush=True)


def format_bytes(n):
    n = float(n)
    for satuan in ("B", "KiB", "MiB", "GiB"):
        if n < 1024 or satuan == "GiB":
            return f"{n:.1f} {satuan}" if satuan != "B" else f"{int(n)} B"
        n /= 1024
    return f"{n:.1f} GiB"


def boleh_upload(total_sekarang, tambahan):
    return total_sekarang + tambahan <= BATAS_AMAN_BYTES


def sanitize_filename(name):
    name = urllib.parse.unquote(str(name or ""))
    name = name.replace("\\", "/").split("/")[-1].strip()
    name = re.sub(r"[^A-Za-z0-9._-]+", "-", name)
    name = name.strip("-._") or "lampiran"
    return name[:120]


def ekstensi(name):
    return Path(name).suffix.lower()


def parse_attachments(body):
    body = body or ""
    pola = [
        r"https://github\.com/user-attachments/assets/[0-9a-fA-F-]{36}",
        r"https://github\.com/[\w.-]+/[\w.-]+/files/\d+/\S+",
    ]
    hasil = []
    for pat in pola:
        for m in re.finditer(pat, body):
            url = m.group(0).rstrip(").,;\"']")
            if url not in hasil:
                hasil.append(url)
    return hasil


def nama_dari_header(resp, url, content_type):
    cd = resp.headers.get("Content-Disposition", "")
    m = re.search(r'filename\*?=(?:UTF-8\'\')?"?([^";]+)"?', cd)
    if m:
        return sanitize_filename(m.group(1))
    segmen = urllib.parse.urlparse(url).path.rstrip("/").split("/")[-1]
    nama = sanitize_filename(segmen)
    if ekstensi(nama) not in EKSTENSI_BOLEH:
        ext = CONTENT_TYPE_EXT.get((content_type or "").split(";")[0].strip().lower())
        if ext:
            dasar = re.sub(r"\.[^.]*$", "", nama) or "lampiran"
            nama = dasar + ext
    return nama


def download(url, destdir):
    req = urllib.request.Request(url, headers={"User-Agent": "BelajarPedia-B2-Connector"})
    with urllib.request.urlopen(req, timeout=180) as resp:
        nama = nama_dari_header(resp, url, resp.headers.get("Content-Type", ""))
        tujuan = Path(destdir) / nama
        total = 0
        with open(tujuan, "wb") as f:
            while True:
                blok = resp.read(1024 * 256)
                if not blok:
                    break
                total += len(blok)
                if total > MAKS_PER_FILE:
                    raise ValueError(f"File {nama} lebih besar dari {format_bytes(MAKS_PER_FILE)} (batas per file).")
                f.write(blok)
    return tujuan, total


def s3_client():
    endpoint = os.environ.get("B2_ENDPOINT", "s3.us-east-005.backblazeb2.com").strip()
    key_id = os.environ.get("B2_KEY_ID", "").strip()
    app_key = os.environ.get("B2_APPLICATION_KEY", "").strip()
    if not key_id or not app_key:
        raise RuntimeError("Env B2_KEY_ID / B2_APPLICATION_KEY belum terisi (GitHub Actions secrets).")
    region = os.environ.get("B2_REGION", "").strip()
    if not region:
        parts = endpoint.split(".")
        region = parts[1] if len(parts) > 1 else "us-east-005"
    import boto3
    return boto3.client(
        "s3",
        endpoint_url=f"https://{endpoint}",
        aws_access_key_id=key_id,
        aws_secret_access_key=app_key,
        region_name=region,
    )


def bucket_name():
    return os.environ.get("B2_BUCKET", "belajarpedia-data").strip()


def daftar_objek(s3, bucket, prefix=""):
    objek = []
    token = None
    while True:
        kwargs = {"Bucket": bucket, "Prefix": prefix}
        if token:
            kwargs["ContinuationToken"] = token
        resp = s3.list_objects_v2(**kwargs)
        for item in resp.get("Contents", []):
            objek.append({"Key": item["Key"], "Size": int(item.get("Size", 0))})
        if not resp.get("IsTruncated"):
            break
        token = resp.get("NextContinuationToken")
        if not token:
            break
    return objek


def total_bucket(s3, bucket):
    return sum(o["Size"] for o in daftar_objek(s3, bucket))


def kunci_unik(s3, bucket, key):
    kandidat = key
    i = 2
    while True:
        try:
            s3.head_object(Bucket=bucket, Key=kandidat)
        except Exception:
            return kandidat
        p = Path(key)
        kandidat = str(p.with_name(f"{p.stem}-{i}{p.suffix}"))
        i += 1


def upload_file(s3, bucket, key, path):
    s3.upload_file(str(path), bucket, key)
    kepala = s3.head_object(Bucket=bucket, Key=key)
    if int(kepala.get("ContentLength", -1)) != Path(path).stat().st_size:
        raise RuntimeError(f"Ukuran di B2 tidak cocok untuk {key}.")
    return key


def github_api(method, path, token, payload=None):
    data = None
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "BelajarPedia-B2-Connector",
    }
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(f"https://api.github.com{path}", data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=60) as resp:
        teks = resp.read().decode("utf-8", "replace")
        return json.loads(teks) if teks else {}


def repo_slug():
    return os.environ.get("GITHUB_REPOSITORY", "nontiss/belajarpedia").strip()


def token_github():
    return os.environ.get("GITHUB_TOKEN", "").strip()


def komentar_issue(nomor, isi):
    token = token_github()
    if not token or not nomor:
        return
    owner_repo = repo_slug()
    try:
        github_api("POST", f"/repos/{owner_repo}/issues/{nomor}/comments", token, {"body": isi})
    except Exception as e:
        log(f"Komentar ke issue gagal (tidak fatal): {e}")


def kunci_selesai(token, nomor):
    selesai = set()
    if not token or not nomor:
        return selesai
    owner_repo = repo_slug()
    try:
        halaman = 1
        while halaman <= 5:
            komen = github_api("GET", f"/repos/{owner_repo}/issues/{nomor}/comments?per_page=100&page={halaman}", token)
            if not isinstance(komen, list) or not komen:
                break
            for k in komen:
                for m in re.finditer(r"<!-- belajarpedia-b2:done ([^>]*?) -->", k.get("body", "") or ""):
                    for kunci in m.group(1).split(","):
                        kunci = kunci.strip()
                        if kunci:
                            selesai.add(kunci)
            if len(komen) < 100:
                break
            halaman += 1
    except Exception as e:
        log(f"Cek komentar lama gagal (lanjut tanpa cek): {e}")
    return selesai


def mode_issue(s3, bucket):
    nomor = os.environ.get("ISSUE_NUMBER", "").strip()
    body = os.environ.get("ISSUE_BODY", "")
    urls = parse_attachments(body)
    if not urls:
        log("Tidak ditemukan URL lampiran GitHub (user-attachments) di isi issue.")
        komentar_issue(nomor, "Lampiran belum terbaca otomatis. Lampirkan file lewat tombol attach/seret file di halaman issue ini (URL-nya muncul sebagai github.com/user-attachments/assets/...), lalu tekan Submit. Bot BelajarPedia akan memindahkannya ke penyimpanan B2 pemilik.")
        return 0

    selesai = kunci_selesai(token_github(), nomor)
    prefix = f"pending/{nomor}/" if nomor else "pending/issue/"
    terunduh = []
    with tempfile.TemporaryDirectory() as tmp:
        sub = Path(tmp) / "dl"
        sub.mkdir()
        for url in urls:
            path, ukuran = download(url, sub)
            if ekstensi(path.name) not in EKSTENSI_BOLEH:
                raise ValueError(f"Jenis file {path.name} tidak diterima. Jenis yang boleh: {', '.join(sorted(EKSTENSI_BOLEH))}.")
            terunduh.append((path, ukuran))

        total = total_bucket(s3, bucket)
        tambahan = sum(u for _, u in terunduh)
        log(f"Total bucket saat ini: {format_bytes(total)}; tambahan: {format_bytes(tambahan)}; batas aman: {format_bytes(BATAS_AMAN_BYTES)}.")
        if not boleh_upload(total, tambahan):
            komentar_issue(nomor, f"Mohon maaf, penyimpanan B2 BelajarPedia sudah mendekati batas gratis 10GB (isi sekarang {format_bytes(total)}). Upload ini DITOLAK otomatis supaya tidak kena biaya. File tidak disimpan.")
            log("DITOLAK: melewati batas aman 9 GiB.")
            return 0

        # Salin isi temp ke path stabil selama upload (temp masih hidup di blok ini)
        penyimpan = []
        for path, ukuran in terunduh:
            kunci_asal = prefix + path.name
            if kunci_asal in selesai:
                log(f"Lewati (sudah pernah tersimpan): {kunci_asal}")
                penyimpan.append((kunci_asal, ukuran, True))
                continue
            kunci = kunci_unik(s3, bucket, kunci_asal)
            upload_file(s3, bucket, kunci, path)
            log(f"Tersimpan: {kunci} ({format_bytes(ukuran)})")
            penyimpan.append((kunci, ukuran, False))

        total2 = total_bucket(s3, bucket)
        baru = [(k, u) for k, u, lama in penyimpan if not lama]
        if baru:
            daftar = "\n".join(f"- `{k}` ({format_bytes(u)})" for k, u, _lama in penyimpan)
            kunci_csv = ",".join(k for k, _u, _lama in penyimpan)
            komentar_issue(nomor, f"Terima kasih, lampiranmu sudah kubuatkan salinan permanen di penyimpanan B2 pemilik BelajarPedia:\n\n{daftar}\n\nTotal isi bucket sekarang {format_bytes(total2)} dari batas aman {format_bytes(BATAS_AMAN_BYTES)}. File berada di folder `pending/` menunggu pemilik memeriksanya.\n\n<!-- belajarpedia-b2:done {kunci_csv} -->")
            token = token_github()
            if token and nomor:
                try:
                    github_api("POST", f"/repos/{repo_slug()}/issues/{nomor}/labels", token, {"labels": ["di-b2"]})
                except Exception:
                    pass
        else:
            log("Semua lampiran sudah pernah tersimpan sebelumnya; tidak ada komentar baru.")
        return 0


def mode_tes(s3, bucket):
    run_id = os.environ.get("GITHUB_RUN_ID", "manual")
    isi = (
        "Tes konektor BelajarPedia B2\n"
        f"Waktu UTC: {datetime.now(timezone.utc).isoformat()}\n"
        f"Run: {run_id}\n"
        "File ini dibuat otomatis oleh workflow Upload ke B2 (mode tes) untuk membuktikan sambungan ke bucket belajarpedia-data.\n"
    )
    total = total_bucket(s3, bucket)
    if not boleh_upload(total, len(isi.encode("utf-8"))):
        raise RuntimeError(f"Bucket sudah melewati batas aman ({format_bytes(total)}). Tes dibatalkan.")
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "tes-konektor.txt"
        path.write_text(isi, encoding="utf-8")
        kunci = kunci_unik(s3, bucket, f"pending/tes-{run_id}/tes-konektor.txt")
        upload_file(s3, bucket, kunci, path)
        log(f"Tes tersimpan: {kunci} ({format_bytes(path.stat().st_size)})")
    objek = daftar_objek(s3, bucket)
    log("Isi bucket setelah tes:")
    for o in sorted(objek, key=lambda x: x["Key"]):
        log(f"- {o['Key']} ({format_bytes(o['Size'])})")
    log(f"Total bucket: {format_bytes(sum(o['Size'] for o in objek))}")
    return 0


def mode_pindah(s3, bucket):
    nomor = os.environ.get("ISSUE_NUMBER", "").strip()
    if not nomor:
        raise RuntimeError("Mode pindah butuh ISSUE_NUMBER.")
    asal = f"pending/{nomor}/"
    tujuan_prefix = f"published/{nomor}/"
    objek = [o for o in daftar_objek(s3, bucket, asal) if o["Key"].startswith(asal)]
    if not objek:
        raise RuntimeError(f"Tidak ada file di {asal} untuk dipindah.")
    pindah = []
    for o in objek:
        kunci = o["Key"]
        sisa = kunci[len(asal):]
        tujuan = tujuan_prefix + sisa
        sumber = {"Bucket": bucket, "Key": urllib.parse.quote(kunci, safe="/~")}
        s3.copy_object(Bucket=bucket, Key=tujuan, CopySource=sumber)
        kepala = s3.head_object(Bucket=bucket, Key=tujuan)
        if int(kepala.get("ContentLength", -1)) != o["Size"]:
            raise RuntimeError(f"Verifikasi salinan gagal untuk {tujuan}; file asal tidak dihapus.")
        s3.delete_object(Bucket=bucket, Key=kunci)
        pindah.append(tujuan)
        log(f"Pindah: {kunci} -> {tujuan}")
    daftar = "\n".join(f"- `{k}`" for k in pindah)
    komentar_issue(nomor, f"File lampiran issue ini sudah diperiksa pemilik dan dipindah ke folder terbit:\n\n{daftar}")
    return 0



def mode_dataset(s3, bucket):
    berkas = [
        (Path("dataset/dataset.jsonl"), "published/dataset-1000/dataset.jsonl"),
        (Path("dataset/manifest.json"), "published/dataset-1000/manifest.json"),
    ]
    for path, _kunci in berkas:
        if not path.exists():
            raise RuntimeError(f"File {path} tidak ditemukan di repo.")
    total = total_bucket(s3, bucket)
    tambahan = sum(path.stat().st_size for path, _k in berkas)
    log(f"Total bucket saat ini: {format_bytes(total)}; tambahan dataset: {format_bytes(tambahan)}; batas aman: {format_bytes(BATAS_AMAN_BYTES)}.")
    if not boleh_upload(total, tambahan):
        raise RuntimeError("Melewati batas aman 9 GiB; upload dataset dibatalkan supaya tidak kena biaya.")
    tersimpan = []
    for path, kunci_asal in berkas:
        kunci = kunci_unik(s3, bucket, kunci_asal)
        upload_file(s3, bucket, kunci, path)
        log(f"Tersimpan: {kunci} ({format_bytes(path.stat().st_size)})")
        tersimpan.append(kunci)
    objek = daftar_objek(s3, bucket)
    log("Isi bucket setelah upload dataset:")
    for o in sorted(objek, key=lambda x: x["Key"]):
        log(f"- {o['Key']} ({format_bytes(o['Size'])})")
    log(f"Total bucket: {format_bytes(sum(o['Size'] for o in objek))}")
    return 0


def mode_dataset_n(s3, bucket, n):
    berkas = [
        (Path(f"dataset/batch{n}/dataset.jsonl"), f"published/dataset-1000-{n}/dataset.jsonl"),
        (Path(f"dataset/batch{n}/manifest.json"), f"published/dataset-1000-{n}/manifest.json"),
    ]
    for path, _kunci in berkas:
        if not path.exists():
            raise RuntimeError(f"File {path} tidak ditemukan di repo.")
    total = total_bucket(s3, bucket)
    tambahan = sum(path.stat().st_size for path, _k in berkas)
    log(f"Total bucket saat ini: {format_bytes(total)}; tambahan dataset batch {n}: {format_bytes(tambahan)}; batas aman: {format_bytes(BATAS_AMAN_BYTES)}.")
    if not boleh_upload(total, tambahan):
        raise RuntimeError("Melewati batas aman 9 GiB; upload dataset dibatalkan supaya tidak kena biaya.")
    tersimpan = []
    for path, kunci_asal in berkas:
        kunci = kunci_unik(s3, bucket, kunci_asal)
        upload_file(s3, bucket, kunci, path)
        log(f"Tersimpan: {kunci} ({format_bytes(path.stat().st_size)})")
        tersimpan.append(kunci)
    objek = daftar_objek(s3, bucket)
    log(f"Isi bucket setelah upload dataset batch {n}:")
    for o in sorted(objek, key=lambda x: x["Key"]):
        log(f"- {o['Key']} ({format_bytes(o['Size'])})")
    log(f"Total bucket: {format_bytes(sum(o['Size'] for o in objek))}")
    return 0


def main():
    mode = os.environ.get("MODE", "issue").strip().lower() or "issue"
    bucket = bucket_name()
    log(f"Mode: {mode}; bucket: {bucket}")
    s3 = s3_client()
    nomor = os.environ.get("ISSUE_NUMBER", "").strip()
    try:
        if mode == "tes":
            return mode_tes(s3, bucket)
        if mode == "pindah":
            return mode_pindah(s3, bucket)
        if mode == "dataset":
            return mode_dataset(s3, bucket)
        if mode.startswith("dataset") and mode[7:].isdigit() and int(mode[7:]) >= 2:
            return mode_dataset_n(s3, bucket, int(mode[7:]))
        return mode_issue(s3, bucket)
    except Exception as e:
        traceback.print_exc()
        pesan = f"Penghubung B2 gagal: {type(e).__name__}: {e}"
        log(pesan)
        if mode == "issue" and nomor:
            komentar_issue(nomor, f"Mohon maaf, penghubung penyimpanan gagal memproses lampiran ini ({type(e).__name__}). Pemilik wiki akan memeriksanya manual; filemu tidak hilang dari issue ini.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
