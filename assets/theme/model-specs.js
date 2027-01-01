document.querySelectorAll('[data-sobi-models]').forEach(list => {
  const models = JSON.parse(list.dataset.sobiModels);
  const box = list.closest('.sobi-detail-copy');
  const initial = models.findIndex(model => !model.out);
  if (!box || initial < 0) return;
  const cta = box.querySelector('[data-quote-add]');
  const originalURL = cta?.href;
  const volume = box.querySelector('[data-volume]');
  const quantity = volume?.querySelector('input');
  const amount = box.querySelector('.sobi-model-price strong');
  const thumbs = box.closest('.sobi-detail-grid')?.querySelectorAll('[data-gallery-thumb]');
  const linkedGallery = thumbs?.length && models.some(model => model.photo);
  function showPhoto(model) {
    if (!linkedGallery) return;
    const thumb = thumbs[(model.photo || 1) - 1];
    if (!thumb) return;
    // Use the same thumbnail handler as manual browsing, without moving focus or the page.
    thumb.click();
    const strip = thumb.parentElement;
    const bounds = strip.getBoundingClientRect();
    const rect = thumb.getBoundingClientRect();
    if (rect.left < bounds.left + 4) strip.scrollLeft += rect.left - bounds.left - 4;
    else if (rect.right > bounds.right - 4) strip.scrollLeft += rect.right - bounds.right + 4;
  }
  let currentModel;
  function refreshPrice() {
    const qty = quantity?.valueAsNumber;
    const valid = quantity && Number.isInteger(qty) && qty >= 1 && qty <= 10000000;
    let price = currentModel.price;
    const rates = currentModel.tiers || [];
    if (volume) {
      const list = volume.querySelector('ul');
      list.replaceChildren();
      const steps = rates.slice();
      if (rates.length && rates[0].min > 1) steps.unshift({min:1});
      for (const [i, step] of steps.entries()) {
        const row = document.createElement('li');
        const label = step.price == null ? currentModel.price : Number(step.price).toLocaleString('vi-VN') + ' ₫';
        row.textContent = 'Từ ' + step.min.toLocaleString('vi-VN') + ' cái · ' + label;
        if (valid && qty >= step.min && qty < (steps[i+1]?.min ?? Infinity)) {
          row.setAttribute('aria-current','true');
          price = label;
        }
        list.append(row);
      }
      if (cta) cta.dataset.quantity = valid ? String(qty) : '';
    }
    if (amount) amount.textContent = price;
  }
  quantity?.addEventListener('input',refreshPrice);
  const groups = [...list.querySelectorAll('.sobi-options')].map(node => {
    const options = [...node.querySelectorAll('[data-model-ids]')].map(button => ({
      button, ids: button.dataset.modelIds.split(',').map(Number)
    }));
    const byRow = [];
    for (const option of options) for (const i of option.ids) byRow[i] = option;
    return { field: node.dataset.field, label: node.getAttribute('aria-label'), options, byRow };
  });
  const declaredAxes = (list.dataset.axes || '').split(',').map(key => groups.find(g => g.field === key)).filter(Boolean);
  // Older model tables may omit an explicit axes list even though several fields form a valid combination matrix.
  // Infer those fields from the rendered options so incompatible values are still visibly disabled.
  const axes = declaredAxes.length ? declaredAxes : groups.filter(group => group.options.length > 1);
  const matrix = !!list.dataset.axes || axes.length > 1;
  // A public code can select the equivalent axis, e.g. material or size.
  function priority(group) {
    if (group.field === 'code' && !axes.includes(group)) {
      return axes.findIndex(axis => models.every((_,i) =>
        axis.byRow[i].ids.join() === group.byRow[i].ids.join()));
    }
    return axes.indexOf(group);
  }
  for (const group of groups) group.rank = priority(group);

  function choose(index) {
    currentModel = models[index];
    const {code,size,text,tiers,price} = currentModel;
    for (const el of list.querySelectorAll('[data-spec-text]')) {
      el.textContent = text[el.dataset.specText] || 'Chưa cung cấp';
    }
    refreshPrice();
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
        const reason = !available.length && (valid.length || ids.every(i => models[i].out)) ? 'Hết hàng' : 'Không phù hợp với lựa chọn hiện tại';
        button.title = button.disabled ? reason : '';
        button.setAttribute('aria-label', button.textContent + (button.disabled ? '. ' + reason : ''));
      }
    }
    const details = groups.filter(g => axes.includes(g) && g.field !== 'code')
      .map(g => g.label + ' ' + g.byRow[index].button.textContent);
    const summary = [code, ...details].filter(Boolean).join(' · ');
    const current = box.querySelector('.sobi-model-current strong');
    if (current) {
      current.textContent = summary;
      current.parentElement.hidden = !summary;
    }
    const title = box.querySelector('.sobi-eyebrow');
    if (title) title.textContent = 'SOBI PACKAGING' + (code ? ' / ' + code : '');
    if (cta) {
      cta.dataset.sku = code;
      // Size has a dedicated editable input. Avoid stale size text after customization.
      cta.dataset.variant = [code,...groups.filter(g=>axes.includes(g) && !['size','code'].includes(g.field))
        .map(g=>g.label+' '+g.byRow[index].button.textContent)].filter(Boolean).join(' · ');
      cta.dataset.size = size || '';
      cta.dataset.rates = JSON.stringify({price,tiers});
      const url = new URL(originalURL);
      if (code) url.searchParams.set('sobi_ma_mau',code);
      cta.href = url.href;
    }
  }
  for (const group of groups) for (const option of group.options) {
    const {button} = option;
    button.addEventListener('click', () => {
      if (button.disabled || option.target == null) return;
      choose(option.target);
      showPhoto(currentModel);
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
