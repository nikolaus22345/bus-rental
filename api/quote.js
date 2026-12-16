// Vercel serverless function: receives the quote form and e-mails it via Resend.
// Env vars (Vercel → Settings → Environment Variables):
//   RESEND_API_KEY  (required)  API key from resend.com
//   QUOTE_TO        (optional)  recipient, default nikolacvitanovic.hr@gmail.com
//   QUOTE_FROM      (optional)  sender, default "Bus Rental Croatia <onboarding@resend.dev>"
const FIELDS = [["name","Name"],["email","E-mail"],["phone","Phone / WhatsApp"],["date","Date"],["from","Pickup"],["to","Destination"],["pax","Passengers"],["vehicle","Vehicle"],["details","Details"],["page","Sent from"]];
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));

module.exports = async (req, res) => {
  if (req.method !== "POST") { res.setHeader("Allow", "POST"); return res.status(405).json({ ok: false, error: "method" }); }
  let b = req.body || {};
  if (typeof b === "string") { try { b = JSON.parse(b); } catch { b = {}; } }
  if (b._honey) return res.status(200).json({ ok: true });
  const email = String(b.email || "").trim();
  if (!String(b.name || "").trim() || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return res.status(400).json({ ok: false, error: "invalid" });
  const key = process.env.RESEND_API_KEY;
  if (!key) return res.status(503).json({ ok: false, error: "not_configured" });
  const rows = FIELDS.filter(([k]) => b[k]).map(([k, l]) => `<tr><td style="padding:6px 12px;color:#555"><b>${l}</b></td><td style="padding:6px 12px">${esc(String(b[k]).slice(0, 3000))}</td></tr>`).join("");
  const text = FIELDS.filter(([k]) => b[k]).map(([k, l]) => `${l}: ${String(b[k]).slice(0, 3000)}`).join("\n");
  const subject = `Upit: ${b.from || "?"} → ${b.to || "?"}${b.pax ? `, ${b.pax} pax` : ""} – bus-rental-croatia.com`;
  try {
    const r = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
      body: JSON.stringify({
        from: process.env.QUOTE_FROM || "Bus Rental Croatia <onboarding@resend.dev>",
        to: [process.env.QUOTE_TO || "nikolacvitanovic.hr@gmail.com"],
        reply_to: email,
        subject: subject.slice(0, 200),
        html: `<h2>New quote request</h2><table>${rows}</table>`,
        text
      })
    });
    if (!r.ok) { console.error("resend", r.status, await r.text()); return res.status(502).json({ ok: false, error: "send" }); }
    return res.status(200).json({ ok: true });
  } catch (e) { console.error(e); return res.status(502).json({ ok: false, error: "send" }); }
};
