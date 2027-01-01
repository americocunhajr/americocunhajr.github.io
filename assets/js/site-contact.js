(function () {
  var container = document.getElementById("email");
  if (!container) return;
  var address = ["americo", "lncc.br"].join("@");
  var link = document.createElement("a");
  link.href = "mailto:" + address;
  link.textContent = address;
  container.replaceChildren(link);
})();
