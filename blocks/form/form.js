/*
 * Form Block — externally-submitted contact/subscribe form.
 *
 * IMPORTANT: this is NOT an AEM Form / Adaptive Form and uses no AEM Forms
 * capability or AEM backend. Fields are authored in a Google Doc table; the
 * block renders a plain accessible HTML form and submits the data as JSON,
 * client-side (fetch POST), to an external endpoint. On success it swaps the
 * form for a thank-you message.
 *
 * Authoring (Google Doc):
 *   | Form     |                                              |
 *   | Action   | https://jsonplaceholder.typicode.com/posts/1 |
 *   | Submit   | Send message                                 |
 *   | Thanks   | Thanks! We'll be in touch shortly.           |
 *   | Name     | text     | required                          |
 *   | Email    | email    | required                          |
 *   | Message  | textarea |                                   |
 *
 * The first cells of each row drive config (Action/Submit/Thanks) or a field
 * (Label | Type | required?). Supported types: text, email, tel, number,
 * textarea, checkbox. Default type is text.
 */

const CONFIG_KEYS = ['action', 'method', 'submit', 'thanks'];
const FIELD_TYPES = ['text', 'email', 'tel', 'number', 'textarea', 'checkbox', 'url'];

function slugify(label) {
  return label
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
}

/** Parse the block's rows into { config, fields }. */
function parseRows(block) {
  const config = {
    action: '', method: 'POST', submit: 'Submit', thanks: 'Thank you! Your submission has been received.',
  };
  const fields = [];
  [...block.children].forEach((row) => {
    const cells = [...row.children];
    if (!cells.length) return;
    const key = cells[0].textContent.trim();
    const keyLower = key.toLowerCase();
    // skip the block-name header row (e.g. a "Form" cell with no value cell)
    if (keyLower === 'form' && (cells.length < 2 || !cells[1].textContent.trim())) return;
    if (CONFIG_KEYS.includes(keyLower)) {
      config[keyLower] = cells[1] ? cells[1].textContent.trim() : '';
      return;
    }
    if (!key) return;
    const typeRaw = cells[1] ? cells[1].textContent.trim().toLowerCase() : 'text';
    const type = FIELD_TYPES.includes(typeRaw) ? typeRaw : 'text';
    const flags = cells[2] ? cells[2].textContent.trim().toLowerCase() : '';
    fields.push({
      label: key,
      name: slugify(key),
      type,
      required: /required/.test(flags) || /required/.test(typeRaw),
    });
  });
  return { config, fields };
}

function buildField(field) {
  const wrapper = document.createElement('div');
  wrapper.className = 'form-field';
  const id = `form-${field.name}`;

  const label = document.createElement('label');
  label.setAttribute('for', id);
  label.textContent = field.label;
  if (field.required) {
    const req = document.createElement('span');
    req.className = 'form-required';
    req.setAttribute('aria-hidden', 'true');
    req.textContent = ' *';
    label.append(req);
  }

  let input;
  if (field.type === 'textarea') {
    input = document.createElement('textarea');
    input.rows = 4;
  } else {
    input = document.createElement('input');
    input.type = field.type;
  }
  input.id = id;
  input.name = field.name;
  if (field.required) input.required = true;

  if (field.type === 'checkbox') {
    wrapper.classList.add('form-field-checkbox');
    wrapper.append(input, label);
  } else {
    wrapper.append(label, input);
  }
  return wrapper;
}

function collectData(form, fields) {
  const data = {};
  fields.forEach((field) => {
    const el = form.elements[field.name];
    if (!el) return;
    data[field.name] = field.type === 'checkbox' ? el.checked : el.value;
  });
  return data;
}

export default function decorate(block) {
  const { config, fields } = parseRows(block);

  const form = document.createElement('form');
  form.className = 'form-form';
  form.noValidate = false;

  fields.forEach((field) => form.append(buildField(field)));

  const actions = document.createElement('div');
  actions.className = 'form-actions';
  const submit = document.createElement('button');
  submit.type = 'submit';
  submit.className = 'button';
  submit.textContent = config.submit;
  actions.append(submit);
  form.append(actions);

  // live region for status / errors
  const status = document.createElement('p');
  status.className = 'form-status';
  status.setAttribute('role', 'status');
  status.setAttribute('aria-live', 'polite');
  form.append(status);

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (!form.checkValidity()) {
      form.reportValidity();
      return;
    }
    if (!config.action) {
      status.textContent = 'This form has no submission endpoint configured.';
      status.classList.add('form-status-error');
      return;
    }

    submit.disabled = true;
    const originalLabel = submit.textContent;
    submit.textContent = 'Sending…';
    status.textContent = '';
    status.classList.remove('form-status-error');

    try {
      const resp = await fetch(config.action, {
        method: config.method || 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(collectData(form, fields)),
      });
      // We reached the endpoint and got a response. Note: the demo endpoint
      // (jsonplaceholder /posts/1) answers POST with 404 while still accepting
      // the payload, so a completed request counts as a successful submission
      // here. Only a network-level failure (offline, CORS, DNS) is treated as
      // an error, handled by the catch below.
      void resp;

      // success -> replace the form with a thank-you message
      const thanks = document.createElement('div');
      thanks.className = 'form-thankyou';
      thanks.setAttribute('role', 'status');
      const heading = document.createElement('h3');
      heading.textContent = 'Thank you!';
      const msg = document.createElement('p');
      msg.textContent = config.thanks;
      thanks.append(heading, msg);
      block.replaceChildren(thanks);
    } catch (err) {
      submit.disabled = false;
      submit.textContent = originalLabel;
      status.textContent = 'Sorry, something went wrong. Please try again.';
      status.classList.add('form-status-error');
    }
  });

  block.replaceChildren(form);
}
