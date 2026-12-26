#!/usr/bin/env python3
"""Workflow sementara: hapus HANYA objek sampel tes di pending/1/ lalu verifikasi dari listing bucket."""
import os
import boto3

BUCKET = "belajarpedia-data"
PREFIX_SAMPEL = "pending/1/"

def fmt(n):
    n = float(n)
    for satuan in ("B", "KiB", "MiB", "GiB"):
        if n < 1024 or satuan == "GiB":
            return f"{n:.1f} {satuan}" if satuan != "B" else f"{int(n)} B"
        n /= 1024
    return f"{n:.1f} GiB"

endpoint = os.environ.get("B2_ENDPOINT", "s3.us-east-005.backblazeb2.com").strip()
s3 = boto3.client(
    "s3",
    endpoint_url=f"https://{endpoint}",
    aws_access_key_id=os.environ.get("B2_KEY_ID", "").strip(),
    aws_secret_access_key=os.environ.get("B2_APPLICATION_KEY", "").strip(),
    region_name="us-east-005",
)

def daftar_semua():
    objek = []
    token = None
    while True:
        kwargs = {"Bucket": BUCKET}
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
    return sorted(objek, key=lambda o: o["Key"])

sebelum = daftar_semua()
total_sebelum = sum(o["Size"] for o in sebelum)
print("SEBELUM HAPUS:")
for o in sebelum:
    print(f"- {o['Key']} ({fmt(o['Size'])})")
print(f"Total sebelum: {fmt(total_sebelum)}")

target = [o for o in sebelum if o["Key"].startswith(PREFIX_SAMPEL)]
print(f"TARGET HAPUS di {PREFIX_SAMPEL}: {len(target)} objek")
for o in target:
    assert o["Key"].startswith(PREFIX_SAMPEL), o["Key"]
    s3.delete_object(Bucket=BUCKET, Key=o["Key"])
    print(f"Terhapus: {o['Key']} ({fmt(o['Size'])})")

sesudah = daftar_semua()
total_sesudah = sum(o["Size"] for o in sesudah)
print("SESUDAH HAPUS:")
for o in sesudah:
    print(f"- {o['Key']} ({fmt(o['Size'])})")
print(f"Total sesudah: {fmt(total_sesudah)}")
sisa = [o["Key"] for o in sesudah if o["Key"].startswith(PREFIX_SAMPEL)]
print(f"Sisa objek di {PREFIX_SAMPEL}: {len(sisa)}")
if sisa:
    print(f"VERIFIKASI GAGAL, masih ada: {sisa}")
    raise SystemExit(1)
print("VERIFIKASI: objek sampel pending/1/ sudah tidak ada di listing bucket.")
