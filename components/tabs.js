function openPage() {
  const pages = [...document.querySelectorAll("section")];
  const current = pages.find(page => "#" + page.id === location.hash) || pages[0];
  for (const page of pages) page.hidden = page !== current;
  for (const tab of document.querySelectorAll("nav a")) {
    if (tab.hash === "#" + current.id) tab.setAttribute("aria-current", "page");
    else tab.removeAttribute("aria-current");
  }
}
window.addEventListener("hashchange", openPage);
openPage();
