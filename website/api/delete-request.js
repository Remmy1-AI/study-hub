import { supabaseConfig } from "./_og/config.js";

const PHONE_RE = /^\+?[0-9]{7,15}$/;

function reply(res, status, body) {
  res.status(status).setHeader("Cache-Control", "no-store").json(body);
}

export default async function handler(req, res) {
  if (req.method !== "POST") {
    res.setHeader("Allow", "POST");
    return reply(res, 405, { ok: false, error: "Method not allowed." });
  }

  const body = typeof req.body === "string" ? safeParse(req.body) : req.body || {};
  if (body.website) return reply(res, 200, { ok: true });

  const phone = String(body.phone || "").replace(/[\s\-()]/g, "");
  const name = String(body.name || "").trim().slice(0, 120);
  if (!PHONE_RE.test(phone)) {
    return reply(res, 400, { ok: false, error: "Enter the phone number you use to sign in to Docket." });
  }

  const { url, anonKey } = supabaseConfig();
  try {
    const r = await fetch(`${url}/rest/v1/deletion_requests`, {
      method: "POST",
      headers: {
        apikey: anonKey,
        Authorization: `Bearer ${anonKey}`,
        "Content-Type": "application/json",
        Prefer: "return=minimal",
      },
      body: JSON.stringify({ phone, name: name || null, source: "web" }),
    });
    if (!r.ok) return reply(res, 502, { ok: false, error: "We could not record your request. Please try again." });
    return reply(res, 200, { ok: true });
  } catch {
    return reply(res, 502, { ok: false, error: "We could not record your request. Please try again." });
  }
}

function safeParse(s) {
  try {
    return JSON.parse(s);
  } catch {
    return {};
  }
}
