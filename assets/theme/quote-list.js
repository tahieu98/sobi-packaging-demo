(() => {
  'use strict';
  if (document.body.classList.contains('ux-builder') || location.search.includes('uxb_iframe')) return;
  const root = new URL(document.querySelector('meta[name="sobi-root"]')?.content ||
    document.querySelector('a.sobi-logo')?.href || '/', document.baseURI);
  const storageKey = 'sobi.quotes.v1:' + root.pathname;
  const forms = [...document.querySelectorAll('.sobi-quote-form')];
  const maxItems = 40;
  const read = () => {
    try {
      const items = JSON.parse(localStorage.getItem(storageKey) || '[]');
      if (!Array.isArray(items)) return [];
      return items.filter(item => item && Number.isSafeInteger(item.id) && item.id > 0 &&
        typeof item.title === 'string' && typeof item.url === 'string' &&
        new URL(item.url).origin === root.origin && new URL(item.url).protocol === root.protocol
      ).slice(0, maxItems);
    } catch {
      return [];
    }
  };
  let items = read();
  const save = () => {
    try {
      if (items.length) localStorage.setItem(storageKey, JSON.stringify(items));
      else localStorage.removeItem(storageKey);
      return true;
    } catch {
      return false;
    }
  };
  const element = (tag, text, className) => {
    const node = document.createElement(tag);
    node.textContent = text;
    if (className) node.className = className;
    return node;
  };
  const renderButtons = () => {
    document.querySelectorAll('[data-quote-add]').forEach(button => {
      const selected = items.some(item => item.id === Number(button.dataset.quoteAdd));
      const onCard = button.classList.contains('sobi-add-quote');
      const label = onCard ? 'Báo giá' : 'Nhận tư vấn mẫu này';
      const action = selected ? 'Xem báo giá (' + items.length + ')' : label;
      const text = onCard ? label : action;
      if (button.textContent.trim() !== text) button.textContent = text;
      button.classList.toggle('is-selected', selected);
      const name = button.closest('.sobi-product-card, .sobi-detail-copy')?.querySelector('h1,h2,h3')?.textContent.trim();
      if (name) button.setAttribute('aria-label', action + ' · ' + name);
      if (onCard) {
        if (selected) button.title = action;
        else button.removeAttribute('title');
      }
    });
    document.querySelectorAll('.sobi-header-quote, .sobi-quick-quote, .sobi-footer-quote').forEach(link => {
      let badge = link.querySelector('.sobi-quote-count');
      if (!items.length) {
        if (badge) link.removeAttribute('aria-label');
        badge?.remove();
        return;
      }
      if (!badge) {
        badge = element('span', '', 'sobi-quote-count');
        link.append(badge);
      }
      badge.textContent = items.length;
      link.setAttribute('aria-label', 'Xem báo giá cho ' + items.length + ' mẫu');
    });
  };
  const line = (item, images) => {
    const group = element('fieldset', '', 'sobi-quote-line');
    const heading = element('div', '', 'sobi-line-heading');
    const title = element('a', item.title);
    title.href = item.url;
    const photo = images?.querySelector('[data-model="' + item.id + '"]')?.cloneNode();
    if (photo) {
      photo.addEventListener('error', () => photo.remove(), {once: true});
      title.prepend(photo);
    }
    const remove = element('button', 'Bỏ mẫu');
    remove.type = 'button';
    remove.setAttribute('aria-label', 'Bỏ mẫu ' + item.title);
    remove.addEventListener('click', () => {
      items = items.filter(entry => entry.id !== item.id);
      save();
      render();
      document.querySelector('.sobi-quote-line button, .sobi-quote-single:not([hidden]) input:checked')?.focus();
    });
    group.setAttribute('aria-label', item.title);
    heading.append(title);
    if (item.sku) heading.append(element('span', (item.variant ? 'Mẫu ' : 'SKU ') + item.sku, 'sobi-line-sku'));
    heading.append(remove);
    group.append(heading);
    const field = (key, label, placeholder) => {
      const wrapper = element('label', label);
      const control = document.createElement(key === 'note' ? 'textarea' : 'input');
      control.name = 'models[' + item.id + '][' + key + ']';
      control.value = item[key] || '';
      control.placeholder = placeholder;
      control.addEventListener('input', () => {
        item[key] = control.value;
        save();
      });
      wrapper.append(control);
      group.append(wrapper);
      return control;
    };
    const quantity = field('quantity', 'Số lượng (cái) *', 'Ví dụ 500');
    Object.assign(quantity, {type: 'number', min: 1, max: 10000000, step: 1, required: true, inputMode: 'numeric'});
    const size = field('size', 'Cao x Ngang x Hông (có thể tùy chỉnh)', 'Ví dụ 17 × 19 × 9 cm');
    size.maxLength = 80;
    const note = field('note', 'Yêu cầu bổ sung (nếu có)', 'Ví dụ: In logo giữa hai mặt, dùng giấy kraft nâu.');
    note.maxLength = 1000;
    note.rows = 2;
    const help = element('small','Nếu cần đặt thiết kế kích thước riêng. Anh/chị vui lòng nhập thông số kích thước mong muốn để Sobi tư vấn và báo giá chính xác.','sobi-size-help');
    help.id = 'sobi-size-help-' + item.id;
    size.setAttribute('aria-describedby',help.id);
    note.parentElement.append(help);
    if (item.rates?.price && Array.isArray(item.rates.tiers)) {
      const unit = element('span','','sobi-line-unit');
      unit.setAttribute('aria-live','polite');
      const recalculate = () => {
        const n = quantity.valueAsNumber;
        const custom = size.value.trim() !== (item.originalSize || '');
        const tier = item.rates.tiers.filter(t=>t && n >= t.min).pop();
        const price = tier ? Number(tier.price).toLocaleString('vi-VN') + ' ₫' : item.rates.price;
        unit.textContent = custom ? 'Kích thước riêng · Liên hệ báo giá' :
          (!quantity.validity.valid || price === 'Liên hệ' ? '' : 'Đơn giá tham khảo · ' + price + '/cái');
      };
      quantity.parentElement.append(unit);
      size.addEventListener('input',recalculate);
      quantity.addEventListener('input',recalculate);
      recalculate();
    }
    return group;
  };
  function render() {
    renderButtons();
    for (const form of forms) {
      const selection = form.querySelector('.sobi-quote-selection');
      if (!selection) continue;
      const single = form.querySelector('.sobi-quote-single');
      single.hidden = !!items.length;
      single.querySelectorAll('input').forEach(input => { input.disabled = single.hidden; });
      form.querySelector('.sobi-quote-summary').hidden = single.hidden;
      selection.hidden = !items.length;
      const helper = form.querySelector('.sobi-size-help[id$="size-help"]');
      if (helper) helper.hidden = !!items.length;
      selection.querySelector('strong').textContent = 'Mẫu cần báo giá (' + items.length + ')';
      const images = selection.querySelector('[data-quote-images]')?.content;
      selection.querySelector('[data-quote-lines]').replaceChildren(...items.map(item => line(item, images)));
    }
  }
  document.addEventListener('click', event => {
    const button = event.target.closest('[data-quote-add]');
    if (!button || event.defaultPrevented || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const id = Number(button.dataset.quoteAdd);
    const card = button.closest('.sobi-product-card');
    const title = (card || button.closest('.sobi-detail-copy'))?.querySelector('h1,h2,h3');
    if (!title || !Number.isSafeInteger(id)) return;
    const selected = items.some(item => item.id === id);
    if (selected && !card) {
      const previous = items.find(item => item.id === id);
      const backup = {...previous};
      setVariant(previous, button);
      if (!save()) { items[items.indexOf(previous)] = backup; return; }
    }
    if (!selected) {
      if (items.length >= maxItems) {
        event.preventDefault();
        window.alert('Bạn đã chọn 40 mẫu. Hãy gửi yêu cầu này trước khi chọn thêm.');
        return;
      }
      const url = card ? card.querySelector('.sobi-product-card-link').href : location.href.split(/[?#]/)[0];
      const item = {id, url, title: title.textContent.trim()};
      setVariant(item, button);
      items.push(item);
      if (!save()) {
        items.pop();
        return;
      }
    }
    event.preventDefault();
    render();
    if (selected || !card) {
      const destination = new URL(button.href);
      destination.searchParams.delete('sobi_mau');
      location.assign(destination.href);
    }
  });
  function setVariant(item, button) {
    item.sku = button.dataset.sku || '';
    const size = button.dataset.size || '';
    const standard = /^\d+(?:[.,]\d+)?(?:\s*[x×*]\s*\d+(?:[.,]\d+)?){2}\s*(?:mm|cm|m)?$/iu.test(size) ? size : '';
    if (standard !== item.originalSize || !item.size) item.size = standard;
    item.originalSize = standard;
    if (button.dataset.quantity) item.quantity = button.dataset.quantity;
    item.rates = button.dataset.rates ? JSON.parse(button.dataset.rates) : null;
    const variant = button.dataset.variant || '';
    if (!variant && !item.variant) return;
    const note = item.note || '';
    const previous = item.variant && note.startsWith(item.variant + '\n') ? item.variant + '\n' : item.variant;
    const custom = previous && (note === previous || previous.endsWith('\n') && note.startsWith(previous))
      ? note.slice(previous.length) : note;
    item.variant = variant;
    const combined = [variant, custom].filter(Boolean).join('\n');
    if (combined.length <= 1000) item.note = combined;
    else window.alert('Ghi chú quá dài để thêm quy cách. Vui lòng kiểm tra ghi chú trước khi gửi.');
  }
  forms.forEach(form => form.addEventListener('sobi:quote-stored', () => {
    items = [];
    save();
    render();
  }));
  const refresh = () => {
    items = read();
    render();
  };
  window.addEventListener('pageshow', event => { if (event.persisted) refresh(); });
  window.addEventListener('storage', event => { if (event.key === storageKey) refresh(); });
  // Catalogue filters can replace the results without a full navigation.
  const observer = new MutationObserver(records => {
    if (records.some(record => [...record.addedNodes].some(node =>
      node.nodeType === 1 && (node.matches('[data-quote-add]') || node.querySelector('[data-quote-add]'))))) renderButtons();
  });
  observer.observe(document.querySelector('#main') || document.body, {subtree: true, childList: true});
  render();
})();
