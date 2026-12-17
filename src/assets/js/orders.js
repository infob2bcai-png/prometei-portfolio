(() => {
  const $ = selector => document.querySelector(selector);
  const filters = document.querySelectorAll('[data-filter]');
  function filter(key) {
    filters.forEach(btn => btn.setAttribute('aria-pressed', btn.dataset.filter === key));
    document.querySelectorAll('[data-group]').forEach(card => {
      card.hidden = key !== 'all' && card.dataset.group !== key;
    });
    $('#studio-ref').hidden = !['architecture','web'].includes(key);
  }
  filters.forEach(btn => btn.onclick = () => filter(btn.dataset.filter));
  document.querySelectorAll('[data-show]').forEach(link => link.onclick = () => filter(link.dataset.show));
  const service = $('#service'), brief = $('#brief'), manual = $('#manual');
  const clear = () => { manual.hidden = true; $('#status').textContent = ''; };
  let reference = '';
  function choose(key, example) {
    if (![...service.options].some(o => o.value === key)) return;
    service.value = key;
    $('#direct').hidden = key !== 'architecture';
    const project = document.getElementById(example === 'studio' ? 'studio' : 'case-' + example);
    reference = project?.dataset.title || '';
    $('#reference').textContent = reference ? 'Inspired by ' + reference : '';
    clear();
  }
  const params = new URLSearchParams(location.search);
  choose(params.get('service'), params.get('project'));
  service.onchange = () => choose(service.value);
  brief.oninput = clear;
  document.querySelectorAll('[data-service]').forEach(link => link.onclick = event => {
    event.preventDefault();
    choose(link.dataset.service, link.dataset.example);
    location.hash = 'request';
    $('#request').scrollIntoView();
    brief.focus({preventScroll:true});
  });
  $('#copy').onclick = async () => {
    const message = ['Hello Prometei, I would like a quote for ' + service.selectedOptions[0].text + '.',
      reference && 'Reference project — ' + reference, brief.value.trim(),
      'Could you suggest a scope, timeline and price?'].filter(Boolean).join('\n\n');
    try {
      await navigator.clipboard.writeText(message);
      $('#status').textContent = 'Copied. Paste your brief into a Freelancer message and send it there.';
    } catch {
      manual.hidden = false;
      manual.value = message;
      manual.select();
      $('#status').textContent = 'Copy the selected message manually, then paste it on Freelancer.';
    }
  };
})();
