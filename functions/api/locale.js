// Cloudflare Pages Function. Country-only hint, no IP, cookies or persistence.
export function onRequestGet({request}) {
  const hint = request.cf?.country;
  const country = typeof hint === "string" && /^[A-Z]{2}$/.test(hint) && !["XX","T1"].includes(hint) ? hint : null;
  return new Response(JSON.stringify({country}),{headers:{"Content-Type":"application/json","Cache-Control":"no-store","X-Content-Type-Options":"nosniff"}});
}
