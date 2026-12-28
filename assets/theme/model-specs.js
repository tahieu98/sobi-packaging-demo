document.querySelectorAll('[data-sobi-models]').forEach(list => {
  const models = JSON.parse(list.dataset.sobiModels);
  const box = list.closest('.sobi-detail-copy');
  const initial = models.findIndex(model => !model.out);
  if (!box || initial < 0) return;
  const cta = box.querySelector('[data-quote-add]');
  const originalURL = cta?.href;
  const groups = [...list.querySelectorAll('.sobi-options')].map(node => {
    const options = [...node.querySelectorAll('[data-model-ids]')].map(button => ({
      button, ids: button.dataset.modelIds.split(',').map(Number)
    }));
    const byRow = [];
    for (const option of options) for (const i of option.ids) byRow[i] = option;
    return { field: node.dataset.field, label: node.getAttribute('aria-label'), options, byRow };
  });
  const axes = (list.dataset.axes || '').split(',').map(key => groups.find(g => g.field === key)).filter(Boolean);
  const matrix = !!list.dataset.axes;
  // A one-to-one code/size mapping allows the same selection from either row.
  function priority(group) {
    if (group.field === 'code' && !axes.includes(group)) {
      const size = axes.find(g => g.field === 'size');
      if (size && models.every((_,i) => size.byRow[i].ids.join() === group.byRow[i].ids.join())) return axes.indexOf(size);
    }
    return axes.indexOf(group);
  }
  for (const group of groups) group.rank = priority(group);

  function choose(index, clickedButton) {
    const {code,price} = models[index];
    const amount = box.querySelector('.sobi-model-price strong');
    if (amount) amount.textContent = price;
    for (const group of groups) {
      for (const option of group.options) {
        const {button,ids} = option;
        const selected = group.byRow[index] === option;
        // Keep earlier axes fixed. Prefer candidates retaining later selections.
        const valid = ids.filter(i => !matrix || (group.rank < 0 ? selected :
          axes.slice(0,group.rank).every(axis => axis.byRow[i] === axis.byRow[index])));
        const available = valid.filter(i => !models[i].out);
        const score = i => axes.reduce((n,axis) => n + Number(axis.byRow[i] === axis.byRow[index]), 0);
        option.target = selected ? index : available.reduce((best,i) =>
          best == null || score(i) > score(best) ? i : best, null);
        button.disabled = option.target == null;
        button.setAttribute('aria-pressed', String(selected));
        // Keep explicit choices highlighted until this field changes, including automatic changes.
        if (!selected || button === clickedButton) button.classList.toggle('is-confirmed', selected);
        const reason = !available.length && (valid.length || ids.every(i => models[i].out)) ? 'Hết hàng' : 'Không phù hợp với lựa chọn hiện tại';
        button.title = button.disabled ? reason : '';
        button.setAttribute('aria-label', button.textContent + (button.disabled ? '. ' + reason : ''));
      }
    }
    const details = groups.filter(g => axes.includes(g) && g.field !== 'code')
      .map(g => g.label + ' ' + g.byRow[index].button.textContent);
    const summary = [code, ...details].join(' · ');
    const current = box.querySelector('.sobi-model-current strong');
    if (current) current.textContent = summary;
    const title = box.querySelector('.sobi-eyebrow');
    if (title) title.textContent = 'SOBI PACKAGING / ' + code;
    if (cta) {
      cta.dataset.sku = code;
      if (matrix) cta.dataset.variant = summary;
      const url = new URL(originalURL);
      url.searchParams.set('sobi_ma_mau',code);
      cta.href = url.href;
    }
  }
  for (const group of groups) for (const option of group.options) {
    const {button} = option;
    button.addEventListener('click', () => {
      if (!button.disabled && option.target != null) choose(option.target, button);
    });
    button.addEventListener('pointerdown', event => {
      if (event.pointerType !== 'mouse' && !button.disabled) button.classList.add('is-touching');
    });
    for (const type of ['pointerup','pointercancel','pointerleave','lostpointercapture']) {
      button.addEventListener(type, () => button.classList.remove('is-touching'));
    }
  }
  choose(initial);
});
