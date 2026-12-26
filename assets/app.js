function applySearch() {
  var box = document.getElementById("search");
  if (!box) return;
  var q = box.value.toLowerCase().trim();
  var cards = document.querySelectorAll(".card");
  var shown = 0;
  cards.forEach(function (card) {
    var hay = card.getAttribute("data-search") || "";
    var ok = q === "" || hay.indexOf(q) !== -1;
    card.classList.toggle("hidden", !ok);
    if (ok) shown = shown + 1;
  });
  var no = document.getElementById("no-result");
  if (no) no.classList.toggle("hidden", shown !== 0);
}
document.addEventListener("DOMContentLoaded", function () {
  var box = document.getElementById("search");
  if (!box) return;
  var params = new URLSearchParams(window.location.search);
  var q0 = params.get("q");
  if (q0) box.value = q0;
  box.addEventListener("input", applySearch);
  applySearch();
});
