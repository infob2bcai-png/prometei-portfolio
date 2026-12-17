(() => {
  const policies = [
    ['Returns policy · § 01', 'Yes, within 30 days of delivery. Keep the receipt and original packaging.',
      'return returns returning item refund refunds exchange unwanted back damaged receipt packaging window days'],
    ['Shipping guide · § 02', 'Use the tracking link in your dispatch email. It may take 24 hours to show the first scan.',
      'tracking track parcel shipping shipment delivery dispatch package status arrive late order shipped courier'],
    ['Billing guide · § 03', 'Open Orders, select your purchase and choose Download invoice to save a PDF.',
      'invoice invoices vat billing payment pdf download tax bill accounting purchase paid']
  ];
  const vocabulary = new Set();
  const model = policies.map(([title, passage, words]) => {
    const tokens = words.split(' ');
    tokens.forEach(word => vocabulary.add(word));
    const section = document.createElement('p');
    section.textContent = title + ' — ' + passage;
    document.querySelector('#sources').append(section);
    return { title, passage, tokens };
  });
  const input = document.querySelector('#question');
  function search() {
    const tokens = (input.value.toLowerCase().match(/[a-z]+/g) || []).filter(t => vocabulary.has(t));
    // Multinomial Naive Bayes with uniform class priors and Laplace smoothing.
    const scores = model.map(doc => ({
      doc, score: tokens.reduce((sum, token) => sum +
        Math.log((1 + doc.tokens.filter(t => t === token).length) /
          (doc.tokens.length + vocabulary.size)), 0)
    })).sort((a,b) => b.score - a.score);
    const top = scores[0];
    document.querySelector('#answer').textContent = top.score - scores[1].score < 0.4
      ? 'No clear match. Ask about one policy at a time or contact support.'
      : top.doc.passage + ' — ' + top.doc.title;
  }
  document.querySelector('#search').addEventListener('submit', event => { event.preventDefault(); search(); });
  document.querySelectorAll('.examples button').forEach(button => button.onclick = () => {
    input.value = button.textContent;
    search();
  });
  search();
})();
