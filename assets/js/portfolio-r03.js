(() => {
  "use strict";
  const page = document.body;
  const query = (selector) => document.querySelector(selector);
  const links = Array.from(document.querySelectorAll(".r03-nav-link"));
  const panels = Array.from(document.querySelectorAll("[data-panel]"));
  const stages = Array.from(document.querySelectorAll(".r03-step"));
  const stageLinks = Array.from(document.querySelectorAll(".r03-step-link"));
  const themeSwitch = query("#r03-theme");
  const sidebar = query("#r03-sidebar");
  const menu = query("#r03-menu");
  const search = query("#r03-dialog");
  const searchInput = query("#r03-query");
  const searchResults = query("#r03-search-results");

  function setTheme(dark) {
    document.documentElement.dataset.r03Theme = dark ? "dark" : "light";
    themeSwitch.setAttribute("aria-pressed", String(dark));
    themeSwitch.textContent = dark ? "Светлая тема" : "Тёмная тема";
  }
  let savedTheme;
  try { savedTheme = localStorage.getItem("portfolio-r03-theme"); } catch {}
  setTheme(savedTheme ? savedTheme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches);
  themeSwitch.addEventListener("click", () => {
    const dark = document.documentElement.dataset.r03Theme !== "dark";
    setTheme(dark);
    try { localStorage.setItem("portfolio-r03-theme", dark ? "dark" : "light"); } catch {}
  });

  function setMenu(open) {
    sidebar.classList.toggle("is-open", open);
    menu.setAttribute("aria-expanded", String(open));
  }
  menu.addEventListener("click", () => setMenu(!sidebar.classList.contains("is-open")));

  function selectAnchor(focus = false) {
    const anchor = document.getElementById(location.hash.slice(1));
    const panel = anchor?.closest("[data-panel]") || query("#overview");
    const stage = anchor?.classList.contains("r03-step") ? anchor : stages[0];
    for (const item of panels) item.hidden = item !== panel;
    for (const item of links) {
      if (item.hash === "#" + panel.id) item.setAttribute("aria-current", "page");
      else item.removeAttribute("aria-current");
    }
    for (const item of stages) item.hidden = item !== stage;
    for (const item of stageLinks) {
      if (item.hash === "#" + stage.id) item.setAttribute("aria-current", "step");
      else item.removeAttribute("aria-current");
    }
    if (focus && anchor?.id !== "main") {
      const title = (anchor || panel).querySelector("h1,h2,h3,h4") || panel.querySelector("h2");
      if (title) {
        title.tabIndex = -1;
        title.focus({ preventScroll: true });
      }
    }
    if (anchor && anchor !== panel) anchor.scrollIntoView({ block: "nearest" });
    else if (focus) window.scrollTo(0, 0);
  }
  window.addEventListener("hashchange", () => selectAnchor(true));
  for (const item of links) {
    item.addEventListener("click", () => {
      setMenu(false);
      if (item.hash === location.hash) selectAnchor(true);
    });
  }

  const searchItems = Array.from(document.querySelectorAll("#work .r03-index-card, .r03-product"))
    .map(item => ({
      label: item.querySelector("h3").textContent,
      description: item.textContent.toLocaleLowerCase("ru"),
      href: item.getAttribute("href") || item.querySelector("a").getAttribute("href"),
    }));
  function renderSearch() {
    const terms = searchInput.value.trim().toLocaleLowerCase("ru").split(/\s+/).filter(Boolean);
    const matches = searchItems.filter(item => terms.every(term => item.description.includes(term)));
    const rendered = matches.slice(0, terms.length ? 15 : 6).map(item => {
      const row = document.createElement("li");
      const action = document.createElement("a");
      action.className = "r03-action";
      action.href = item.href;
      action.textContent = item.label;
      action.addEventListener("click", () => search.close());
      row.append(action);
      return row;
    });
    searchResults.replaceChildren(...rendered);
    query("#r03-search-status").textContent = matches.length ? (terms.length ? "Результатов " + matches.length : "") : "Ничего не найдено.";
  }
  function openSearch() {
    if (search.open) return;
    renderSearch();
    search.showModal();
    searchInput.focus();
  }
  query("#r03-search").addEventListener("click", openSearch);
  searchInput.addEventListener("input", renderSearch);
  document.addEventListener("keydown", (event) => {
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
      event.preventDefault();
      openSearch();
    }
  });

  const volume = query("#r03-volume");
  const money = new Intl.NumberFormat("ru-RU", { style: "currency", currency: "RUB", minimumFractionDigits: 0, maximumFractionDigits: 2 });
  volume.addEventListener("change", () => {
    // Illustrated inputs mirror the full public calculator.
    query("#r03-unit").textContent = money.format(3 * 700 / 60 + 12000 / Number(volume.value));
  });

  if (!window.PORTFOLIO_CONFIG?.analyticsToken) query("#consent").hidden = true;
  page.classList.add("r03-js");
  document.querySelectorAll("[data-enhanced]").forEach(element => { element.hidden = false; });
  selectAnchor();
})();
