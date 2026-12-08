// ===== CONFIGURAÇÃO =====
// Número de WhatsApp com indicativo, só números (ex.: 351912345678)
const WHATSAPP = "351968202794";

// Cada link com data-wa="mensagem" abre o WhatsApp com essa mensagem já escrita.
document.querySelectorAll("[data-wa]").forEach((a) => {
  const msg = a.getAttribute("data-wa") || "Olá Joana!";
  a.href = `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(msg)}`;
  a.target = "_blank";
  a.rel = "noopener";
});

document.querySelectorAll("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));

// ===== PAGAMENTOS (Stripe / Klarna) =====
// Quando os links estiverem prontos, cole-os aqui. Os botões só aparecem no site
// quando o link correspondente estiver preenchido.
const PAY_LINKS = {
  // Formações Natural Brows / Beauty Lips
  "inscricao": "https://buy.stripe.com/7sYbIUgNgdBY3o3gNmaVa04",      // Inscrição 200€ (NB / BL)
  "grupo": "https://buy.stripe.com/3cI14g68C1Tg3o3gNmaVa06",          // NB grupo · restante 1.090€
  "individual": "https://buy.stripe.com/dRmcMY8gKapM3o38gQaVa05",     // NB individual · restante 1.390€
  "masterclass": "",                                                   // NB masterclass 600€ (sem link)
  "bl-grupo": "https://buy.stripe.com/3cI14g68C1Tg3o3gNmaVa06",       // BL grupo · restante 1.090€
  "bl-individual": "https://buy.stripe.com/dRmcMY8gKapM3o38gQaVa05",  // BL individual · restante 1.390€
  "bl-masterclass": "",                                                // BL masterclass 850€ (sem link)
  // Formação Método Pigment
  "pg-grupo": "https://buy.stripe.com/3cI4gsdB4cxU9Mr54EaVa03",       // Pigment 590€
  "pg-vip": "https://buy.stripe.com/3cI4gsdB4cxU9Mr54EaVa03",         // Pigment VIP 590€ (mesmo link)
  "pg-inscricao": "",                                                  // Pigment inscrição (sem link)
  // Tratamentos
  "tr-sessao": "https://buy.stripe.com/dRmbIUeF87dAbUz68IaVa01",      // 1ª sessão 290€ (NB, BL, Shadow Eyes)
  "tr-artebrows": "https://buy.stripe.com/aFa14g2Wq8hEgaP9kUaVa02",   // ArteBrows 1ª sessão 350€
  "tr-pack": "https://buy.stripe.com/6oU9AMdB4apMe2H54EaVa00",        // Pack da Bonita 555€
  "sinal": "",
};
document.querySelectorAll("[data-pay]").forEach((a) => {
  const url = PAY_LINKS[a.getAttribute("data-pay")];
  if (url) { a.href = url; a.target = "_blank"; a.rel = "noopener"; a.hidden = false; }
  else { a.hidden = true; }
});

// Esconde o botão flutuante do WhatsApp quando já há botões de WhatsApp à vista
// (secção final, "Onde estamos" e rodapé), para não tapar texto nem botões.
(() => {
  const fab = document.querySelector(".wa-float");
  if (!fab || !("IntersectionObserver" in window)) return;
  const zones = document.querySelectorAll(".bg-olive, #visita, .site-footer, .hero");
  const visible = new Set();
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => (e.isIntersecting ? visible.add(e.target) : visible.delete(e.target)));
    fab.classList.toggle("off", visible.size > 0);
  }, { threshold: 0.01 });
  zones.forEach((z) => io.observe(z));
})();

// Contadores: o número sobe até ao valor final quando aparece no ecrã.
(() => {
  const els = document.querySelectorAll("[data-count]");
  const reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  const fmt = (n) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ".");
  const run = (el) => {
    const end = +el.dataset.count, suf = el.dataset.suffix || "", t0 = performance.now(), dur = end > 100 ? 2200 : 1400;
    const step = (t) => {
      const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      el.textContent = fmt(Math.round(end * e)) + suf;
      if (k < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  if (reduce || !("IntersectionObserver" in window)) return;
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { run(e.target); io.unobserve(e.target); } }), { threshold: 0.6 });
  els.forEach((el) => io.observe(el));
})();

// Linha "Ou em 3x sem juros com Klarna" de cada preço: clicável, vai direto ao pagamento desse preço.
document.querySelectorAll(".price").forEach((card) => {
  const pays = card.querySelectorAll("a[data-pay]:not([hidden])");
  const pay = pays[pays.length - 1];
  const line = card.querySelector(".klarna-line");
  if (!pay || !line) return;
  const a = document.createElement("a");
  a.className = line.className + " is-link";
  a.innerHTML = 'Também pode pagar com <span class="kl-pill">Klarna</span> em 3x sem juros. <u>Carregue aqui</u> →';
  a.href = pay.href; a.target = "_blank"; a.rel = "noopener";
  line.replaceWith(a);
});

// Botão "Copiar número" (MB WAY)
document.querySelectorAll("[data-copy]").forEach((b) => {
  b.addEventListener("click", async () => {
    const old = b.textContent;
    try { await navigator.clipboard.writeText(b.getAttribute("data-copy")); b.textContent = "Número copiado ✓"; }
    catch (e) { b.textContent = "968 202 794"; }
    setTimeout(() => (b.textContent = old), 2500);
  });
});
