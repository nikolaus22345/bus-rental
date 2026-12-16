# bus-rental-croatia.com

Statični web (78 stranica) za ključnu riječ **bus rental croatia**. Bez frameworka i bez build koraka: Vercel servira HTML direktno.

## Deploy na Vercel
1. Na vercel.com: **Add New → Project → Import** `nikolaus22345/bus-rental`.
2. Framework Preset: **Other**. Build Command: prazno. Output Directory: prazno (root). **Deploy**.
3. **Settings → Domains → Add** `bus-rental-croatia.com` i `www.bus-rental-croatia.com` (www preusmjeri na glavnu).
4. Kod registrara domene postavi DNS kako Vercel pokaže (obično `A @ 76.76.21.21` i `CNAME www cname.vercel-dns.com`).

## Forma za upite
Forma šalje upit preko FormSubmit-a na `nikolacvitanovic.hr@gmail.com` (endpoint u `_generator/site_data.py`, `FORM_ENDPOINT`).
**Prvi upit s nove domene** FormSubmit ne prosljeđuje odmah: na Gmail stiže mail "Activate Form" i treba kliknuti **Activate**. Nakon toga svi upiti stižu na Gmail.
Gumb "Send via WhatsApp" otvara WhatsApp na +385 97 601 9558.

## Izmjene sadržaja
Tekstovi i cijene su u `_generator/*.py`. Nakon izmjene:
```
python3 _generator/gen.py
```
pa commit i push; Vercel sam objavi novu verziju.
