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
          ? "File pilihanmu: " + names.join(", ") + ". Upload file ini ke folder uploads di GitHub lewat tombol Add file, lalu tulis nama filenya di isi artikel."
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
    var issueTitle = encodeURIComponent("Artikel baru: " + title);
    var issueBody = encodeURIComponent("Judul: " + title + "\nKategori: " + cat + "\n\n" + body);
    issueLink.href = "https://github.com/nontiss/wiki-latihan-ai/issues/new?title=" + issueTitle + "&body=" + issueBody;
    issueLink.textContent = "Kirim juga lewat GitHub Issue";
    issueLink.classList.remove("hidden");
  });
});
