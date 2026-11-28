const form = document.getElementById("delete-form");
const status = document.getElementById("form-status");
const btn = document.getElementById("submit-btn");

function show(msg, ok) {
  status.textContent = msg;
  status.className = "form-status " + (ok ? "ok" : "err");
}

form.addEventListener("submit", async (ev) => {
  ev.preventDefault();
  const data = Object.fromEntries(new FormData(form));
  if (!/^\+?[0-9]{7,15}$/.test(String(data.phone || "").replace(/[\s\-()]/g, ""))) {
    show("Enter the phone number you use to sign in to Docket.", false);
    return;
  }
  btn.disabled = true;
  show("Sending...", true);
  try {
    const res = await fetch("/api/delete-request", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });
    const out = await res.json().catch(() => ({}));
    if (!res.ok || !out.ok) throw new Error(out.error || "Something went wrong. Please try again.");
    form.reset();
    show("Request received. We will delete your account and data within 30 days.", true);
  } catch (err) {
    show(err.message, false);
  } finally {
    btn.disabled = false;
  }
});
