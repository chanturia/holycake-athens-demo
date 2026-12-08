(() => {
  const menu = document.getElementById("main-nav");
  const toggle = document.getElementById("menu-button");

  function setMenu(open) {
    menu.classList.toggle("open", open);
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? "Κλείσιμο μενού" : "Άνοιγμα μενού");
    toggle.querySelector(".menu-icon").textContent = open ? "×" : "☰";
  }
  toggle.addEventListener("click", () => setMenu(toggle.getAttribute("aria-expanded") !== "true"));
  document.addEventListener("keydown", event => {
    if (event.key === "Escape" && menu.classList.contains("open")) {
      setMenu(false);
      toggle.focus();
    }
  });
  document.addEventListener("click", event => {
    if (menu.classList.contains("open") && !event.target.closest(".rail")) setMenu(false);
  });
  document.addEventListener("focusin", event => {
    if (menu.classList.contains("open") && !event.target.closest(".rail")) setMenu(false);
  });
  window.matchMedia("(min-width:831px)").addEventListener("change", () => setMenu(false));
  document.documentElement.classList.add("js");

  function localDay() {
    const now = new Date();
    const pad = number => String(number).padStart(2, "0");
    return [now.getFullYear(), pad(now.getMonth() + 1), pad(now.getDate())].join("-");
  }

  const order = document.getElementById("cake-form");
  const contact = document.getElementById("contact-form");
  if (order) {
    const design = document.getElementById("design");
    const date = document.getElementById("pickup");
    const portions = document.getElementById("portions");
    const cards = new Map(Array.from(document.querySelectorAll(".design-card"), card => [card.id, card]));
    const share = document.getElementById("share-design");
    const status = document.getElementById("share-status");
    const manual = document.getElementById("manual-share");
    const result = document.getElementById("cake-result");

    function select(id) {
      design.value = cards.has(id) ? id : "";
      for (const [key, card] of cards) {
        const selected = key === design.value;
        card.classList.toggle("selected", selected);
        card.querySelector(".choice-note").textContent = selected ? "Επιλεγμένο" : "Επιλογή σχεδίου";
        card.querySelector(".pick").setAttribute("aria-label", (selected ? "Επιλεγμένο σχέδιο — " : "Διάλεξε το σχέδιο — ") + card.querySelector(".cake-name").textContent);
      }
      share.disabled = !design.value;
      status.textContent = "";
      manual.hidden = true;
      result.replaceChildren();
      design.setCustomValidity("");
    }
    function syncHash() { select(location.hash.slice(1)); }
    window.addEventListener("hashchange", syncHash);
    for (const [key, card] of cards) {
      card.querySelector(".pick").addEventListener("click", event => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || event.button > 0) return;
        event.preventDefault();
        select(key);
        if (window.matchMedia("(max-width:640px)").matches) {
          const behavior = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";
          document.getElementById("request-panel").scrollIntoView({block:"start", behavior});
          design.focus({preventScroll:true});
        }
      });
    }
    design.addEventListener("change", () => select(design.value));
    share.addEventListener("click", async () => {
      if (!cards.has(design.value)) return;
      const selectedId = design.value;
      const url = new URL("designs.html", location.href);
      url.hash = selectedId;
      try {
        await navigator.clipboard.writeText(url.href);
        if (design.value === selectedId) status.textContent = "Αντιγράφηκε ο σύνδεσμος για το σχέδιο «" + design.selectedOptions[0].textContent + "».";
      } catch {
        if (design.value !== selectedId) return;
        status.textContent = "Αντίγραψε αυτόν τον σύνδεσμο.";
        manual.hidden = false;
        manual.value = url.href;
        manual.focus();
        manual.select();
      }
    });
    function updateDay() { date.min = localDay(); }
    updateDay();
    window.addEventListener("pageshow", updateDay);
    date.addEventListener("focus", updateDay);
    order.addEventListener("input", event => {
      if (event.target.setCustomValidity) event.target.setCustomValidity("");
      result.replaceChildren();
    });
    order.addEventListener("submit", event => {
      event.preventDefault();
      updateDay();
      design.setCustomValidity(cards.has(design.value) ? "" : "Διάλεξε ένα σχέδιο.");
      date.setCustomValidity(!date.value ? "Συμπλήρωσε ημερομηνία παραλαβής." : date.value < date.min ? "Διάλεξε σημερινή ή μεταγενέστερη ημερομηνία." : "");
      const count = portions.valueAsNumber;
      portions.setCustomValidity(Number.isSafeInteger(count) && count > 0 ? "" : "Γράψε τον αριθμό των μερίδων ως θετικό ακέραιο.");
      if (!order.reportValidity()) return;
      const [year, month, day] = date.value.split("-");
      const heading = document.createElement("strong");
      heading.textContent = "Προεπισκόπηση αιτήματος";
      const summary = document.createElement("p");
      summary.textContent = design.selectedOptions[0].textContent + " · " + day + "/" + month + "/" + year + " · " + count + (count === 1 ? " μερίδα" : " μερίδες");
      const note = document.createElement("p");
      note.textContent = "Δεν στάλθηκε αίτημα και δεν αποθηκεύτηκαν στοιχεία.";
      result.replaceChildren(heading, summary, note);
    });
    order.querySelector("fieldset").disabled = false;
    order.querySelector("[type=submit]").disabled = false;
    syncHash();
  }

  if (contact) {
    const name = document.getElementById("visitor-name");
    const email = document.getElementById("visitor-email");
    const message = document.getElementById("message");
    const result = document.getElementById("contact-result");
    contact.addEventListener("input", event => {
      if (event.target.setCustomValidity) event.target.setCustomValidity("");
      result.replaceChildren();
    });
    contact.addEventListener("submit", event => {
      event.preventDefault();
      name.setCustomValidity(name.value.trim() ? "" : "Γράψε το όνομά σου.");
      email.setCustomValidity(!email.value.trim() ? "Γράψε τη διεύθυνση email σου." : email.validity.typeMismatch ? "Έλεγξε τη διεύθυνση email σου, π.χ. onoma@example.com." : "");
      message.setCustomValidity(message.value.trim() ? "" : "Γράψε ένα μήνυμα.");
      if (!contact.reportValidity()) return;
      result.textContent = "Η δοκιμή ολοκληρώθηκε. Δεν στάλθηκε μήνυμα και δεν αποθηκεύτηκαν στοιχεία.";
    });
    contact.querySelector("fieldset").disabled = false;
    contact.querySelector("[type=submit]").disabled = false;
  }
})();
