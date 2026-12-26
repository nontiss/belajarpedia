function shuffleCards() {
  var list = document.querySelector(".list");
  if (!list) return;
  var cards = Array.prototype.slice.call(list.querySelectorAll(".card"));
  for (var i = cards.length - 1; i > 0; i--) {
    var j = Math.floor(Math.random() * (i + 1));
    var tmp = cards[i];
    cards[i] = cards[j];
    cards[j] = tmp;
  }
  cards.forEach(function (card) {
    list.appendChild(card);
  });
}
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
  shuffleCards();
  var params = new URLSearchParams(window.location.search);
  var q0 = params.get("q");
  if (q0) box.value = q0;
  box.addEventListener("input", applySearch);
  var btn = document.getElementById("shuffle");
  if (btn) btn.addEventListener("click", function () {
    shuffleCards();
    applySearch();
  });
  applySearch();
});
