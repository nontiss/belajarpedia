function slugify(s) {
  return s.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "") || "artikel-baru";
}
document.addEventListener("DOMContentLoaded", function () {
  var form = document.getElementById("kirim-form");
  var issueLink = document.getElementById("issue-link");
  var filesInput = document.getElementById("files");
  var filesNote = document.getElementById("files-note");
  if (filesInput) {
    filesInput.addEventListener("change", function () {
      var names = [];
      for (var i = 0; i !== filesInput.files.length; i++) names.push(filesInput.files[i].name);
      if (filesNote) {
        filesNote.textContent = names.length
          ? "File pilihanmu: " + names.join(", ") + ". Lampiran ini belum terunggah dari halaman ini: tekan tombol GitHub Issue di bawah, lalu lampirkan file yang sama di halaman issue itu. Bot akan menyalinnya ke penyimpanan B2 pemilik wiki (maksimal 50 MB per file)."
          : "";
      }
    });
  }
  if (!form) return;
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var title = document.getElementById("title").value.trim();
    var cat = document.getElementById("category").value.trim() || "Umum";
    var summ = document.getElementById("summary").value.trim();
    var tags = document.getElementById("tags").value.trim();
    var body = document.getElementById("body").value.trim();
    if (!title || !body) return;
    var md = ["---", "title: " + title, "category: " + cat, "summary: " + summ, "tags: " + tags, "---", "", body, ""].join("\n");
    var blob = new Blob([md], { type: "text/markdown" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = slugify(title) + ".md";
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
    var issueTitle = encodeURIComponent("Upload B2: " + title);
    var issueBodyText = "Judul: " + title + "\nKategori: " + cat + "\n\nIsi artikel:\n" + body + "\n\nLampiran (lampirkan file lewat tombol attach di halaman ini, lalu Submit):\n- \n\n<!-- belajarpedia-upload-b2 -->";
    var issueBody = encodeURIComponent(issueBodyText);
    issueLink.href = "https://github.com/nontiss/belajarpedia/issues/new?title=" + issueTitle + "&body=" + issueBody;
    issueLink.textContent = "Kirim lampiran lewat GitHub Issue (bot menyalinnya ke B2)";
    issueLink.classList.remove("hidden");
  });
});
