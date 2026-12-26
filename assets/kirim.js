function slugify(s) {
  return s.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "") || "artikel-baru";
}
document.addEventListener("DOMContentLoaded", function () {
  var form = document.getElementById("kirim-form");
  var filesInput = document.getElementById("files");
  var filesNote = document.getElementById("files-note");
  var downloadBtn = document.getElementById("download-md");
  function field(id) {
    var el = document.getElementById(id);
    return el ? el.value.trim() : "";
  }
  function collect() {
    var names = [];
    if (filesInput) {
      for (var i = 0; i !== filesInput.files.length; i++) names.push(filesInput.files[i].name);
    }
    var consentEl = document.getElementById("consent");
    return {
      title: field("title"),
      category: field("category") || "Umum",
      summary: field("summary"),
      tags: field("tags"),
      body: field("body"),
      sourceUrl: field("source-url"),
      license: field("license"),
      consent: consentEl ? consentEl.checked : false,
      fileNames: names
    };
  }
  function issueUrl(d) {
    var lampiran = d.fileNames.length
      ? "File yang mau dilampirkan: " + d.fileNames.join(", ") + " (lampirkan ulang file ini lewat tombol attach di halaman issue ini)"
      : "tidak ada lampiran";
    var bodyText = [
      "Judul: " + d.title,
      "Kategori: " + d.category,
      "Ringkasan: " + d.summary,
      "Kata kunci: " + d.tags,
      "",
      "Isi artikel (Markdown):",
      d.body,
      "",
      "URL sumber: " + (d.sourceUrl || "(karya sendiri)"),
      "Pernyataan lisensi: " + d.license + " — Saya menyatakan isi ini boleh dipublikasikan di BelajarPedia dan dipakai ulang sesuai lisensi tersebut.",
      "",
      "Lampiran (opsional): " + lampiran + " (maksimal 50 MB per file)"
    ].join("\n");
    return "https://github.com/nontiss/belajarpedia/issues/new?template=artikel-baru.md"
      + "&title=" + encodeURIComponent("Artikel baru: " + d.title)
      + "&body=" + encodeURIComponent(bodyText);
  }
  function downloadMd(d) {
    var md = ["---", "title: " + d.title, "category: " + d.category,
              "summary: " + d.summary, "tags: " + d.tags, "---", "", d.body, ""].join("\n");
    var blob = new Blob([md], { type: "text/markdown" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = slugify(d.title) + ".md";
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
  }
  if (filesInput) {
    filesInput.addEventListener("change", function () {
      var d = collect();
      if (filesNote) {
        filesNote.textContent = d.fileNames.length
          ? "File pilihanmu: " + d.fileNames.join(", ") + ". Lampiran ini belum terunggah dari halaman ini: setelah menekan tombol kirim, lampirkan file yang sama di halaman GitHub Issue-nya."
          : "";
      }
    });
  }
  if (!form) return;
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var d = collect();
    if (!d.title || !d.body || !d.license || !d.consent) return;
    window.open(issueUrl(d), "_blank", "noopener");
  });
  if (downloadBtn) {
    downloadBtn.addEventListener("click", function () {
      var d = collect();
      if (!d.title || !d.body) return;
      downloadMd(d);
    });
  }
});
