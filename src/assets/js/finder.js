(() => {
  const aliases = {
    flat:'property', apartment:'property', realty:'property', listings:'property',
    chatbot:'assistant', bot:'assistant', deck:'pitch', slides:'presentation',
    book:'booking', appointments:'appointment', schedule:'scheduling', plans:'plan',
    websites:'website', sites:'website', interiors:'interior', drawings:'drawing'
  };
  const words = text => (text.toLowerCase().match(/[a-z0-9]+/g) || [])
    .filter(w => w.length > 2 && !['the','and','for','with','need','want','our','what','how','can','you','this','that'].includes(w))
    .map(w => Object.hasOwn(aliases,w) ? aliases[w] : w);
  const documents = [...document.querySelectorAll('[data-title]')].map(card => {
    const terms = new Map();
    const body = [...card.querySelectorAll('dd')].map(el => el.textContent).join(' ');
    for (const word of words(card.dataset.title + ' ' + body))
      terms.set(word, (terms.get(word) || 0) + 1);
    return { card, terms };
  });
  const result = document.querySelector('#matches');
  document.querySelector('#query').oninput = event => {
    result.replaceChildren();
    if (!event.target.value.trim()) return;
    const scores = new Map();
    for (const word of new Set(words(event.target.value))) {
      const hits = documents.filter(doc => doc.terms.has(word));
      const idf = Math.log((documents.length + 1) / (hits.length + 1));
      for (const {card,terms} of hits) {
        const tf = 1 + Math.log(terms.get(word));
        scores.set(card, (scores.get(card) || 0) + tf * idf);
      }
    }
    if (!scores.size) result.textContent = 'No match. Try “booking”, “assistant” or “interior”.';
    [...scores].sort((a,b) => b[1]-a[1]).slice(0,4).forEach(([card]) => {
      const link = document.createElement('a');
      link.href = '#' + card.id;
      link.textContent = card.dataset.title + ' →';
      link.onclick = () => {
        document.querySelector('[data-filter="all"]').click();
        card.querySelector('details').open = true;
      };
      result.append(link);
    });
  };
})();
