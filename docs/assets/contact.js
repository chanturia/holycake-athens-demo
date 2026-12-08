(() => {
  const contact = document.getElementById("contact-form");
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
})();
