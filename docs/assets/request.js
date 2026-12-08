(() => {
  const order = document.getElementById("cake-form");
  function localDay() {
    const now = new Date();
    const pad = number => String(number).padStart(2, "0");
    return [now.getFullYear(), pad(now.getMonth() + 1), pad(now.getDate())].join("-");
  }
  const design = document.getElementById("design");
  const date = document.getElementById("pickup");
  const portions = document.getElementById("portions");
  const cards = new Map(Array.from(document.querySelectorAll(".design-card"), card => [card.id, card]));
  const share = document.getElementById("share-design");
  const status = document.getElementById("share-status");
  const manual = document.getElementById("manual-share");
  const result = document.getElementById("cake-result");
  const thumb = document.getElementById("design-thumb");
  const draft = document.getElementById("message-draft");
  const draftText = document.getElementById("draft-text");
  const draftStatus = document.getElementById("draft-status");
  const draftPost = document.getElementById("draft-post");
  const manualMessage = document.getElementById("manual-message");
  const readback = document.getElementById("pickup-readback");
  const longDate = new Intl.DateTimeFormat("el-GR", {dateStyle:"long", timeZone:"UTC"});
  const weekdayDate = new Intl.DateTimeFormat("el-GR", {dateStyle:"full", timeZone:"UTC"});

  function parsePickup() {
    let iso = date.value.trim();
    if (date.type !== "date") {
      const local = /^(\d{1,2})\/(\d{1,2})\/(\d{4})$/.exec(iso);
      if (local) iso = local[3] + "-" + local[2].padStart(2, "0") + "-" + local[1].padStart(2, "0");
    }
    if (!/^\d{4}-\d{2}-\d{2}$/.test(iso)) return null;
    const parsed = new Date(iso + "T12:00:00Z");
    if (!Number.isFinite(parsed.getTime()) || parsed.toISOString().slice(0, 10) !== iso) return null;
    return {iso, parsed};
  }
  function readDate() {
    const value = parsePickup();
    readback.textContent = value && value.iso >= date.min ? weekdayDate.format(value.parsed) : "";
  }
  if (date.type !== "date") {
    document.getElementById("date-format").hidden = false;
    date.placeholder = "ΗΗ/ΜΜ/ΕΕΕΕ";
  }

  function clearDraft() {
    result.replaceChildren();
    draft.hidden = true;
    draftText.textContent = "";
    draftStatus.textContent = "";
    draftPost.removeAttribute("href");
    manualMessage.hidden = true;
    manualMessage.value = "";
  }

  function select(id) {
    design.value = cards.has(id) ? id : "";
    for (const [key, card] of cards) {
      const selected = key === design.value;
      card.classList.toggle("selected", selected);
      card.querySelector(".choice-note").textContent = selected ? "Επιλεγμένο" : "Επιλογή σχεδίου";
    }
    const chosen = cards.get(design.value);
    thumb.replaceChildren();
    thumb.hidden = !chosen;
    if (chosen) {
      const mini = chosen.querySelector(".photo img").cloneNode();
      mini.alt = "";
      mini.sizes = "64px";
      mini.loading = "eager";
      thumb.append(mini);
    }
    share.disabled = !design.value;
    status.textContent = "";
    manual.hidden = true;
    manual.value = "";
    clearDraft();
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
      } else if (event.detail === 0) {
        design.focus();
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
  date.addEventListener("input", readDate);
  date.addEventListener("change", readDate);
  order.addEventListener("input", event => {
    if (event.target.setCustomValidity) event.target.setCustomValidity("");
    clearDraft();
  });
  order.addEventListener("submit", event => {
    event.preventDefault();
    updateDay();
    design.setCustomValidity(cards.has(design.value) ? "" : "Διάλεξε ένα σχέδιο.");
    const pickup = parsePickup();
    let dateError = "";
    if (!date.value) dateError = "Συμπλήρωσε ημερομηνία παραλαβής.";
    else if (!pickup) dateError = "Γράψε μια έγκυρη ημερομηνία.";
    else if (pickup.iso < date.min) dateError = "Διάλεξε σημερινή ή μεταγενέστερη ημερομηνία.";
    date.setCustomValidity(dateError);
    const count = portions.valueAsNumber;
    portions.setCustomValidity(Number.isSafeInteger(count) && count > 0 ? "" : "Γράψε τον αριθμό των μερίδων ως θετικό ακέραιο.");
    if (!order.reportValidity()) return;
    const label = design.selectedOptions[0].textContent;
    const day = longDate.format(pickup.parsed);
    const servings = count + (count === 1 ? " μερίδα" : " μερίδες");
    const original = cards.get(design.value).querySelector(".original-post").href;
    draftText.textContent = "Καλησπέρα σας! Με ενδιαφέρει το σχέδιο «" + label + "» για " + servings + ", με παραλαβή στις " + day + ". Υπάρχει διαθεσιμότητα; Ποια θα ήταν η τιμή; Ευχαριστώ πολύ!";
    draftPost.href = original;
    result.textContent = "Η προεπισκόπηση είναι έτοιμη. Δεν στάλθηκε αίτημα και δεν αποθηκεύτηκαν στοιχεία.";
    draftStatus.textContent = "";
    draft.hidden = false;
    document.getElementById("draft-title").focus();
  });
  document.getElementById("copy-message").addEventListener("click", async () => {
    if (draft.hidden || !draftText.textContent) return;
    const message = draftText.textContent + "\n\n" + draftPost.href;
    try {
      await navigator.clipboard.writeText(message);
      if (!draft.hidden && message === draftText.textContent + "\n\n" + draftPost.href) draftStatus.textContent = "Το μήνυμα αντιγράφηκε.";
    } catch {
      if (draft.hidden || message !== draftText.textContent + "\n\n" + draftPost.href) return;
      manualMessage.value = message;
      manualMessage.hidden = false;
      manualMessage.focus();
      manualMessage.select();
      draftStatus.textContent = "Το κείμενο είναι επιλεγμένο. Χρησιμοποίησε την εντολή αντιγραφής της συσκευής σου.";
    }
  });
  order.querySelector("fieldset").disabled = false;
  order.querySelector("[type=submit]").disabled = false;
  syncHash();
})();
